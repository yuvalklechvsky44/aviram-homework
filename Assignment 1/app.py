from contextlib import closing

import docker
from flask import Flask, jsonify
from requests.exceptions import RequestException

app = Flask(__name__)


@app.get("/containers")
def containers():
    try:
        with closing(docker.from_env(timeout=5)) as client:
            running = client.api.containers(filters={"status": "running"})
    except (docker.errors.DockerException, RequestException):
        return jsonify(error="Container engine unavailable"), 503

    return jsonify([item["Names"][0].lstrip("/") for item in running])