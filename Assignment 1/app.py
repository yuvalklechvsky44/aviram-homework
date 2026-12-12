from contextlib import closing

import docker
from flask import Flask, jsonify, request
from requests.exceptions import RequestException

app = Flask(__name__)


@app.get("/containers")
def containers():
    source_ip = request.headers.get("X-Real-IP", "-")
    print(f"path=/containers source_ip={source_ip}", flush=True)

    try:
        with closing(docker.from_env(timeout=5)) as client:
            running = client.api.containers(
                filters={"status": "running"}
            )
    except (docker.errors.DockerException, RequestException):
        return jsonify(error="Container engine unavailable"), 503

    return jsonify([
        item["Names"][0].lstrip("/")
        for item in running
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)