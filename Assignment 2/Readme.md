# Assignment 2 · Nginx reverse proxy

The `build-nginx-proxy` pipeline publishes a custom Nginx image to Docker Hub. Nginx forwards requests to Flask at `flask-inventory:8000` and sends the client IP it sees in the `X-Real-IP` request header.

## Files

| File | Responsibility |
| --- | --- |
| [Jenkinsfile](Jenkinsfile) | Builds and pushes the Nginx image and archives its Git commit tag. |
| [Dockerfile](Dockerfile) | Copies the proxy configuration into the official Nginx image. |
| [default.conf](default.conf) | Listens on port 80, forwards requests to Flask and sets the `Host` and `X-Real-IP` headers. |

## Verify

With the manual test containers running on the same network and Nginx published on localhost port 8081, call the proxy and check the header received by Flask.

```powershell
curl.exe -i http://127.0.0.1:8081/containers
podman logs --tail 10 flask-inventory 2>&1 | Select-String 'source_ip='
```

## Expected response

Nginx returns **HTTP 200 OK** and Flask’s list of running containers. The Flask log shows the source IP. Names and addresses vary by machine.

```json
["jenkins", "flask-inventory", "nginx-proxy-check"]
```

```text
path=/containers source_ip=10.89.0.1
```
