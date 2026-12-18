#!/bin/bash

set -xe

api_image="hive-box"
test_image="test-api-server"

#print versions
kind version
kubectl version

# - Build Docker image hive-box test-api-server
docker build -t "$api_image:latest" ../
docker build -t "$test_image:latest" .

# - kind load docker-image hive-box test-api-server
kind load docker-image "$api_image:latest" "$test_image:latest"

# - apply manifests/ingress-controller
kubectl apply -f ../manifests/ingress-controller.yml
echo "Waiting for deployment of nginx ingress controller..."
# sleep 20
kubectl wait --for=condition=Ready --timeout=2m -n ingress-nginx --all pods

# - apply manifests
kubectl apply -f ../manifests/
echo "Waiting for deployment of api backend..."
kubectl wait --for=condition=Ready --timeout=2m --all pods

# - apply k8s job
kubectl apply -f k8s-test-api-server.yml
echo "Waiting for test job to finish..."
kubectl wait --for=condition=complete --timeout=1m job/api-server-test

# - Check job logs SUCCESS/FAIL
kubectl logs -l type=api-server-test

SUCCESS=$(kubectl get job api-server-test -o jsonpath='{.status.succeeded}')
if [ $SUCCESS != '1' ]; then
    exit 1;
fi

echo "K8s Component test successful"
