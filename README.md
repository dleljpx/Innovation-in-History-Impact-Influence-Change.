# Innovation-in-History-Impact-Influence-Change.

The project is a small Flask website that serves the NHD project in `index.html`.

## Deploying

Deploy this repository as a Python web service. Set the build command to:

```sh
pip install -r requirements.txt
```

Set the start command to:

```sh
gunicorn app:app
```

The included `Procfile` also declares this start command for hosts that use it.
