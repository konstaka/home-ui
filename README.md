# home-ui

To develop:

```
$ source .venv/bin/activate
$ python3 main.py
```

To deploy:

```
$ source .venv/bin/activate
$ ./deploy.sh
```

Configure light groups by creating a `env` folder in the project root with a `light.json` file:

```
{
    "light.group_id": ["light.entity_id", "light.entity_id2"],
    ...
}
```

With this, you can switch the whole group on and off at once, independent of Home Assistant's area settings.