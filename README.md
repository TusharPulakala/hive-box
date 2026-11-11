# Hive-Box

Version: v0.0.2
[![CI/Tests](https://github.com/TusharPulakala/hive-box/actions/workflows/ci.yml/badge.svg)](https://github.com/TusharPulakala/hive-box/actions/workflows/ci.yml) [![OSSF](https://github.com/TusharPulakala/hive-box/actions/workflows/scorecard.yml/badge.svg)](https://github.com/TusharPulakala/hive-box/actions/workflows/scorecard.yml)
A scalable RESTful api that tracks environmental sensor data from openSenseMap.  
The api has below endpoints:-
1. /version - returns the current app version
2. /temperature - returns current average temperature based on real world senseBoxes reading
3. /metrics - returns default prometheus metrics

### Features:
- Fetch real world temperature readings from around the world
- Uses Opensense data from community developed and maintained Senseboxes
- Containerised api for easy deployment
- Kubernetes core manifests for quick and easy deployment to cluster
- Nginx Ingress service for security and scalability

### Usage:
Prerequisites: 
- Docker ([Docker Docs](https://docs.docker.com/engine/install/))
- Prometheus ([Prometheus Docs](https://prometheus.io/docs/))
- Kubernetes ([Kubernetes Docs](https://kubernetes.io/docs/home/))

Clone this repository to your local system
```bash
git clone https://github.com/Tusharcoder18/hive-box.git
```
Rename .env.example to .env and update the box ids as required. These values can also be set as environment variables.

Build the docker image
```bash
docker build -t hive-box .
```

To test local setup K8s cluster using tools such as KIND or Minikube.
Load the hive box docker image into the cluster. (Please refer to respective local cluster tool docs)

Install Nginx ingress service to cluster
```
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/controller-v1.15.1/deploy/static/provider/cloud/deploy.yaml
```

Apply core manifests to deploy the api backend to K8s cluster
```
kubectl apply -f manifests/
```

Port forward localhost to cluster
```
kubectl port-forward -n ingress-nginx services/ingress-nginx-controller 3000:80
```

Access the api
```
curl --connect-to demo.hive-box.com:80:127.0.0.1:3000 http://demo.hive-box.com/api/version
```
Note: The port-forwarding and dns resolution mentioned above is the easiest way to demo the working of local setup. This is not suitable for production environments.

### Project Structure:

```text
/
├── Dockerfile
├── README.md
├── api
│   ├── __init__.py
│   ├── .env.example
│   └── main.py
├── manifests
│   ├── deployment.yml
│   └── ingress-service.yml
├── prometheus.yml
├── pyproject.toml
├── tests
│   ├── test_api_metrics.py
│   ├── test_api_root.py
│   ├── test_api_temperature.py
│   └── test_api_version.py
└── uv.lock
```
