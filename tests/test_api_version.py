"""
Test Suite to test version reporting
"""
import re
from fastapi.testclient import TestClient
from api import main

client = TestClient(main.app)

def test_version_endpoint():
    """
    Should return current api version
    """
    response = client.get("/version")
    assert response.status_code == 200, "Server failed due to internal error"
    version = response.json()["API Version"]
    assert re.match(r"v\d\.\d\.\d", version), "API Version is incorrect"
