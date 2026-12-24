"""
Integration test inside k8s cluster
"""
import re
import os
import requests
import pytest

IN_K8S = bool(os.environ.get("KUBERNETES_SERVICE_HOST"))

pytestmark = pytest.mark.skipif(
    not IN_K8S,
    reason="Requires a Kubernetes cluster (KUBERNETES_SERVICE_HOST not set)",
)
SERVICE_URL = os.getenv("SERVICE_URL", "http://demo.hive-box.com/api")

def test_api_version():
    """
    Should return current api version
    """
    try:
        response = requests.get(f"{SERVICE_URL}/version", timeout=10)
        assert response.status_code == 200, "Server failed due to internal error"
        api_version = response.json()["API Version"]
        assert re.match(r"v\d\.\d\.\d", api_version), "API Version is incorrect"
    except KeyError:
        pytest.fail("API Version key is not present in response")
    except requests.exceptions.ConnectionError:
        pytest.fail(f"Cannot connect to {SERVICE_URL} — set a valid SERVICE_URL env variable")

def test_api_temperature():
    """
    Should return average temperature
    """
    try:
        response = requests.get(f"{SERVICE_URL}/temperature", timeout=10)
        assert response.status_code == 200, "Server failed due to internal error"
        avg_temp = response.json()["Average Temperature"]
        status = response.json()["Status"]
        assert -30 < float(avg_temp) < 50, "Average Temperature is invalid"
        assert status in ["Too Cold", "Good", "Too Hot"], "Temperature Status is invalid"
    except KeyError:
        pytest.fail("Average Temperature or Status key is not present in response.")
    except requests.exceptions.ConnectionError:
        pytest.fail(f"Cannot connect to {SERVICE_URL} — set a valid SERVICE_URL env variable")

def test_api_metrics():
    """
    Should return api metrics
    """
    try:
        response = requests.get(f"{SERVICE_URL}/metrics/", timeout=10)
        assert response.status_code == 200, "Server failed due to internal error"
    except requests.exceptions.ConnectionError:
        pytest.fail(f"Cannot connect to {SERVICE_URL} — set a valid SERVICE_URL env variable")
