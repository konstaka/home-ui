import os
from requests import *
from dotenv import load_dotenv
import json

load_dotenv()

url = os.environ.get("HASS_URL")
token = os.environ.get("HASS_TOKEN")
headers = {
    "Authorization": "Bearer {token}".format(token=token),
    "Content-Type": "application/json",
}

group_lookup = {}

# load the optional area-light mappings from env
# with this json you can group lights together independent of Home Assistant
with open('env/light.json') as groups_json:
  groups = json.load(groups_json)
  for group_id in groups.keys():
    for entity_id in groups[group_id]:
      group_lookup[entity_id] = group_id

def get_states(group_ids = []):
  resJson = []
  try:
    res = get(
      "{host}/api/states".format(host=url), 
      headers=headers,
      timeout=5
    )
    resJson = res.json()
  except exceptions.RequestException as e:
    print(e, flush=True)
  states = {}
  for group_id in group_ids:
    states[group_id] = ""
  for entity in resJson:
    entity_id = entity["entity_id"]
    if entity_id in group_ids:
      # default - use a homeassistant entity directly
      group_id = entity_id
      states[group_id] = entity["state"]
    elif entity_id in group_lookup and group_lookup[entity_id] in group_ids:
      # use grouped lights from env/light.json
      group_id = group_lookup[entity_id]
      # ignoring possible malfunctioning lights
      if states[group_id] not in ["on", "off"]:
        states[group_id] = entity["state"]
  return states

def switch_area(area_id, state):
  print(
    "Switching area {area_id} to {state}".format(area_id=area_id, state=state),
    flush=True
  )
  try:
    res = post(
      "{host}/api/services/light/turn_{state}".format(host=url, state=state), 
      headers=headers, 
      timeout=5,
      json={"area_id": area_id}
    )
  except exceptions.RequestException as e:
    print(e, flush=True)
