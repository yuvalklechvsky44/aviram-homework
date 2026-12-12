# Assignment 4 · Order processing with RabbitMQ and KEDA

The demo submits 300 orders to RabbitMQ. Python workers calculate each total and return the results. KEDA scales RabbitMQ between 0 and 1 pod based on active client pods, and the workers between 0 and 5 pods based on queue length.

## Files

| File | Responsibility |
| --- | --- |
| [orders.py](orders/orders.py) | Generates orders, calculates totals and verifies 300 distinct results. |
| [requirements.txt](orders/requirements.txt) | Pins Pika, the Python client for RabbitMQ. |
| [Dockerfile](orders/Dockerfile) | Builds one Python image for the worker and demo. |
| [workloads.yaml](orders/workloads.yaml) | Defines the RabbitMQ Service, persistent StatefulSet and worker Deployment. |
| [scaling.yaml](orders/scaling.yaml) | Configures the two KEDA scaling policies and RabbitMQ authentication. |
| [demo.yaml](orders/demo.yaml) | Starts a Kubernetes Job that submits orders and checks the results. |

## Verify

With the application deployed in `orders-lab`, watch the pods in one PowerShell window.

```powershell
kubectl --context kind-keda-lab -n orders-lab get pods --watch
```

From the repository root in a second PowerShell window, start the demo and follow its logs.

```powershell
$job = kubectl --context kind-keda-lab -n orders-lab create -f ".\Assignment 4\orders\demo.yaml" -o name
kubectl --context kind-keda-lab -n orders-lab logs -f $job --pod-running-timeout=180s
```

## Expected response

RabbitMQ starts first, then worker pods appear as the queue fills. The demo should print the following lines.

```text
Submitted 300 orders
order-42: 3 × ₪20 = ₪60.00 (processed)
PASS: verified 300 distinct orders and their totals
```

After the workers finish and both cooldowns pass, confirm that `order-worker` and `rabbitmq` each show **0/0** under **READY**.

```powershell
kubectl --context kind-keda-lab -n orders-lab get deployment,statefulset
```
 