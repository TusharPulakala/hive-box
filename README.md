# Hive-Box

Version: v0.1.0
[![CI/Tests](https://github.com/TusharPulakala/hive-box/actions/workflows/ci.yml/badge.svg)](https://github.com/TusharPulakala/hive-box/actions/workflows/ci.yml) [![OSSF](https://github.com/TusharPulakala/hive-box/actions/workflows/scorecard.yml/badge.svg)](https://github.com/TusharPulakala/hive-box/actions/workflows/scorecard.yml)
A secure and scalable RESTful api that tracks environmental sensor data from openSenseMap. Readily deployable to Kubernetes cluster using core manifests.
The api has below endpoints:-
1. /version - returns the current app version
2. /temperature - returns current average temperature based on real world senseBoxes reading
3. /metrics - returns default prometheus metrics

### Features:
- Fetch real world temperature readings from around the world
- Uses Opensense data from community developed and maintained Senseboxes
- Kubernetes core manifests for quick and easy deployment to cluster
- Nginx Ingress service for security and scalability
- Metrics observability using Prometheus and Grafana

### Usage:
Prerequisites: 
- Docker ([Docker Docs](https://docs.docker.com/engine/install/))
- Prometheus ([Prometheus Docs](https://prometheus.io/docs/))
- Kubernetes ([Kubernetes Docs](https://kubernetes.io/docs/home/))
- KIND (Optional, for local K8s cluster)

Clone this repository to your local system
```bash
git clone https://github.com/Tusharcoder18/hive-box.git
```
Rename .env.example to .env and update the box ids as required. These values can also be set as environment variables.

Build the docker image
```bash
docker build -t hive-box .
```
Install Nginx ingress controller to cluster
```
kubectl apply -f manifests/ingress-controller.yml
```

Apply core manifests to deploy the api backend and ingress service
```
kubectl apply -f manifests/
```

Access the API inside the cluster using custom hostname (only for internal use)
```
curl http://demo.hive-box.com/api/version
```

### Project Structure:

```text
.
├── Dockerfile
├── README.md
├── api
│   ├── __init__.py
│   └── main.py
├── manifests
│   ├── custom-coredns.yml
│   ├── deployment.yml
│   ├── ingress-controller.yml
│   └── ingress-service.yml
├── prometheus.yml
├── pyproject.toml
├── tests
│   ├── Dockerfile
│   ├── k8s-component-test.sh
│   ├── k8s-test-api-server.yml
│   ├── requirements.txt
│   ├── test_api_metrics.py
│   ├── test_api_root.py
│   ├── test_api_server.py
│   ├── test_api_temperature.py
│   └── test_api_version.py
└── uv.lock
```

### Testing
Execute the shell script `tests/k8s-component-test.sh` to setup and install the project locally inside a kind cluster. It builds the images, applies manifests and executes a test job inside the cluster to check if api responds internally.
Note: kind/kubectl should be installed and cluster should be created already
