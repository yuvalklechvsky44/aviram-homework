# Assignment 3 · Flask and Nginx integration test

The `verify-flask-nginx` pipeline pulls the latest successfully published Flask and Nginx images. It starts both containers on a private network, publishes only Nginx on a free localhost port and requests `GET /containers`.

## Files

| File | Responsibility |
| --- | --- |
| [jobs.groovy](../jobs.groovy) | Triggers verification after a successful Nginx build. |
| [Jenkinsfile](Jenkinsfile) | Reads the archived image tags, starts both containers, checks the response and source IP, then removes the test containers and network. |

## Verify

Run **verify-flask-nginx → Build Now** in Jenkins and open **Console Output**. Jenkins discovers the port and runs this command on the WSL agent with `$address` set to the Nginx loopback address.

```bash
curl.exe --noproxy "*" --silent --show-error \
  --retry 5 --retry-connrefused --retry-delay 1 --max-time 5 \
  --output inventory-response.json --write-out '%{http_code}' \
  "http://$address/containers"
```

## Expected response

The request returns **HTTP 200 OK** and a JSON array containing both test container names. Jenkins checks the Flask log for the source IP and finishes with **SUCCESS** after cleanup.

Example console excerpts for build 4 follow. The port, IP and build number vary.

```text
Testing http://127.0.0.1:33905/containers
HTTP status: 200
path=/containers source_ip=10.89.0.1
Finished: SUCCESS
```
