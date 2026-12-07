import os  #retreiving env variables
import json  #converting the sensor data to JSON format
import random   # to generate the simulated sensor data
import time   #to wait 10 seconds between sending messages

from datetime import datetime, timezone   #to get the timestamps in UTC
from dotenv import load_dotenv  #load credentials from .env file
from azure.iot.device import IoTHubDeviceClient, Message  #connecting to IoT hub


def generate_sensor_data(location):

    conditions = {
        "dows-lake": {
            "ice": (33, 36),
            "surface": (-7, -3)
        },
        "fifth-avenue": {
            "ice": (26, 29),
            "surface": (-4, -1)
        },
        "nac": {
            "ice": (21, 24),
            "surface": (-2, 1)
        }
    }

    config = conditions[location]

    return {
        "location": location,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(random.uniform(*config["ice"]), 2),
        "surfaceTemperature": round(random.uniform(*config["surface"]), 2),
        "snowAccumulation": round(random.uniform(0, 8), 2),
        "externalTemperature": round(random.uniform(-18, -3), 2)
    }



load_dotenv()

devices = {
    "dows-lake": os.getenv("DOWS_LAKE_CONNECTION_STRING"),
    "fifth-avenue": os.getenv("FIFTH_AVENUE_CONNECTION_STRING"),
    "nac": os.getenv("NAC_CONNECTION_STRING")
}

# empty dictionary to hold the IoT Hub clients for each location
clients = {}


# Establish connections to IoT Hub
for location, connection_string in devices.items():

    if not connection_string:
        raise ValueError(f"Missing credentials for {location}")

    client = IoTHubDeviceClient.create_from_connection_string(
        connection_string
    )

    client.connect()
    clients[location] = client

    print(f"{location}: Connected to IoT Hub")


try:
    while True:
        for location, client in clients.items():

            sensor_data = generate_sensor_data(location)

            message = Message(json.dumps(sensor_data))
            message.content_encoding = "utf-8"
            message.content_type = "application/json"

            client.send_message(message)

            print(f"{location}: Telemetry sent successfully")
            print(json.dumps(sensor_data, indent=4))

        time.sleep(10)

except KeyboardInterrupt:
    print("\nStopping sensor simulator...")

finally:
    for client in clients.values():
        client.shutdown()

    print("All devices disconnected.")

