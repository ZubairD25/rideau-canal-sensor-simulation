# Rideau Canal Skateway Sensor Simulation

Simulates IoT sensors at three locations along the Rideau Canal Skateway and sends telemetry data to Azure IoT Hub for downstream processing and storage.

## Overview

This project simulates IoT sensors deployed at:

- Dow's Lake
- Fifth Avenue
- National Arts Centre (NAC)

Each sensor generates measurements every 10 seconds and transmits the data to Azure IoT Hub. The telemetry can then be processed by Azure Stream Analytics and stored in Azure Cosmos DB and Azure Blob Storage.

## Technologies Used

- Python
- Azure IoT Device SDK
- Azure IoT Hub
- Azure Stream Analytics
- Azure Cosmos DB
- Azure Blob Storage
- Python-dotenv
- JSON

---

## Prerequisites

Before running the simulator, ensure you have:

- Python installed
- An active Azure subscription
- An Azure IoT Hub instance
- Three registered IoT devices
- Device connection strings for each registered device

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/ZubairD25/rideau-canal-sensor-simulation.git
cd rideau-canal-sensor-simulation
```

### Create a Virtual Environment

```powershell
python -m venv .venv
```

### Activate the Virtual Environment (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file based on `.env.example`.

Populate the file with the connection strings for your registered Azure IoT devices.

Example:

```env
DOWS_LAKE_CONNECTION_STRING=your_connection_string
FIFTH_AVENUE_CONNECTION_STRING=your_connection_string
NAC_CONNECTION_STRING=your_connection_string
```

---

## Usage

Start the simulator:

```bash
python sensor_simulator.py
```

The simulator will:

1. Load device connection strings from the `.env` file
2. Connect each simulated device to Azure IoT Hub
3. Generate sensor readings every 10 seconds
4. Send telemetry in JSON format
5. Display transmitted readings in the terminal

---

## Project Structure

```text
rideau-canal-sensor-simulation/
├── sensor_simulator.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## Main Components

### sensor_simulator.py

Main application responsible for:

- Generating simulated sensor readings
- Establishing device connections
- Sending telemetry to Azure IoT Hub

### requirements.txt

Contains required Python packages.

### .env.example

Template for required environment variables.

### .gitignore

Prevents sensitive files and local development artifacts from being committed.

---

## Key Functions

| Function | Purpose |
|-----------|----------|
| `generate_sensor_data(location)` | Generates simulated sensor measurements |
| `load_dotenv()` | Loads environment variables from `.env` |
| `IoTHubDeviceClient.create_from_connection_string()` | Creates an IoT Hub device client |
| `client.connect()` | Establishes a connection to Azure IoT Hub |
| `json.dumps()` | Converts sensor data to JSON |
| `client.send_message()` | Sends telemetry messages |
| `client.shutdown()` | Closes the device connection |

---

## Sensor Data Format

Sensor readings are transmitted as JSON messages.

### Example Message

```json
{
  "location": "dows-lake",
  "timestamp": "2026-12-07T05:46:28.178476+00:00",
  "iceThickness": 34.32,
  "surfaceTemperature": -3.13,
  "snowAccumulation": 6.57,
  "externalTemperature": -6.23
}
```

### Schema

| Field | Data Type | Description |
|---------|---------|-------------|
| `location` | String | Unique identifier of the sensor location |
| `timestamp` | String | UTC timestamp |
| `iceThickness` | Number | Ice thickness in centimetres |
| `surfaceTemperature` | Number | Ice surface temperature in Celsius |
| `snowAccumulation` | Number | Snow accumulation in centimetres |
| `externalTemperature` | Number | External temperature in Celsius |

---

## Troubleshooting

### Python Module Not Found

Ensure the virtual environment is activated and install dependencies:

```bash
pip install -r requirements.txt
```

### Missing Device Credentials

Verify that:

- The `.env` file exists
- All device connection strings are present
- Variable names match the application configuration

### PowerShell Blocks Virtual Environment Activation

Run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Then reactivate the virtual environment.

### IoT Hub Authentication Error

Verify that:

- The connection strings are correct
- The devices are registered in IoT Hub
- The connection strings belong to the intended devices

### Dashboard Does Not Display New Readings

Azure Stream Analytics processes data in time windows. Wait for aggregation to complete and for results to be written to Cosmos DB.

> **Note**
>
> Stop the simulator and Azure Stream Analytics job when not in use to avoid unnecessary Azure costs.

---

