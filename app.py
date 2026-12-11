from pathlib import Path

from flask import Flask, send_file

app = Flask(__name__)


@app.get("/")
def home():
    return send_file(Path(__file__).with_name("index.html"))
