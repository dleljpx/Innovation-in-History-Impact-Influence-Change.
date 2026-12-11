# Innovation-in-History-Impact-Influence-Change.

The project is a small Flask website that serves the NHD project in `index.html`.

## Deploying

Deploy this repository as a Python web service. Set the build command to:

```sh
pip install -r requirements.txt
```

Set the start command to:

```sh
python main.py
```

The entrypoint listens on `0.0.0.0` and uses the port provided in the `PORT`
environment variable (defaulting to `8000`). The included `Procfile` declares
the same start command for hosts that use it.
