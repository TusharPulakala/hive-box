"""HiveBox API Core"""
import os
import requests
import dotenv
from fastapi import FastAPI, HTTPException
from prometheus_client import make_asgi_app
from . import __version__

app = FastAPI(root_path="/api")
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)
dotenv.load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

@app.get("/")
def hello_world():
    "Returns Hello World"
    return {"Body": "Hello World!"}

@app.get("/version")
def app_version():
    "Return the current app version"
    return {"API Version": __version__}

@app.get("/temperature")
def avg_temperature():
    """
    Returns the average temperature based on all sensebox data
    Future Improvements: Add parameters functionality
    """
    debug = os.getenv("HIVEBOX_DEBUG", "False")
    base_url = os.getenv("BASE_URL", "https://api.opensensemap.org/boxes/")
    box_ids = os.getenv(
        "BOX_IDS", 
        "68a93536e035980007f6036b,689fffee29cb2f00079914d8,689ffa2829cb2f00078f774b"
        )

    temps = []
    for box in box_ids.split(","):
        response = requests.get(base_url + box, timeout=10)
        if response.status_code == 200:
            data = response.json()
            sensors = data["sensors"]
            for sensor in sensors:
                if "emperature" in sensor["title"]:
                    # print(float(sensor["lastMeasurement"]["value"]))
                    temps.append(float(sensor["lastMeasurement"]["value"]))
                    break
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail={"Status": response.status_code, "Body": "Internal Error"}
                )

    avg_temp = sum(temps) / len(temps)
    if avg_temp <= 10:
        status = "Too Cold"
    elif avg_temp >= 37:
        status = "Too Hot"
    else:
        status = "Good"

    if debug == "True":
        print("Base Url: " + base_url)
        print("Box Ids: " + box_ids)

    return {
        "Average Temperature": str(avg_temp), 
        "Status": status
        }

if __name__ == "__main__":
    print(app_version())
