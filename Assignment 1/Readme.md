# Assignment 1 · Flask container inventory

The `build-flask-inventory` pipeline publishes a Python image to Docker Hub. When a client calls `GET /containers`, Flask asks the local container engine for running containers and returns their names as a JSON array.

## Files

| File | Responsibility |
| --- | --- |
| [jobs.groovy](../jobs.groovy) | The Jenkins Job DSL seed reads this script to create all three pipelines and configure their order. |
| [Jenkinsfile](Jenkinsfile) | Checks out Git, builds this directory, pushes the image and archives its tag. |
| [app.py](app.py) | Handles the request, logs the incoming `X-Real-IP` header and queries the engine through the Docker Python SDK. |
| [requirements.txt](requirements.txt) | Pins Flask and the Docker SDK. |
| [Dockerfile](Dockerfile) | Installs dependencies before copying the app so source edits can reuse the dependency layer. Runs `python app.py` as UID 1001 on port 8000. |

## Verify

With the Flask test container running on local port 8000, send a request to list the running containers.

```powershell
curl.exe -i http://127.0.0.1:8000/containers
```

## Expected response

Expect HTTP `200 OK` and a JSON array of running container names. For example, if Jenkins and the Flask test container are running, the response body looks like this.

```json
["jenkins", "flask-inventory-test"]
```
