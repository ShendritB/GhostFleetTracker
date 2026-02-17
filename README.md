# Ghost Fleet Tracker

A high-end, real-time IoT Dashboard for tracking a global cargo fleet with a stunning Cyberpunk aesthetic.

![Built with Python](https://img.shields.io/badge/Python-FastAPI-blue)
![MQTT](https://img.shields.io/badge/MQTT-HiveMQ-orange)
![Frontend](https://img.shields.io/badge/Frontend-Tailwind%20CSS-cyan)

## Features

- **Real-time Ship Tracking** - 5 vessels with GPS, speed, and fuel telemetry
- **Dark Cyberpunk UI** - Glowing neon accents, glassmorphism, grid backgrounds
- **Live Map** - Leaflet.js with CartoDB Dark Matter tiles and custom ship markers
- **Real-time Charts** - ApexCharts showing fleet fuel consumption trends
- **WebSocket Updates** - Instant data push without page refresh
- **MQTT Integration** - Industry-standard IoT protocol via HiveMQ public broker

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, FastAPI, Uvicorn |
| Messaging | MQTT (paho-mqtt), HiveMQ |
| Real-time | WebSockets |
| Frontend | HTML5, Tailwind CSS, JavaScript |
| Map | Leaflet.js + CartoDB Dark Matter |
| Charts | ApexCharts |

## Quick Start

### 1. Install Dependencies

```powershell
cd GhostFleetTracker
pip install -r requirements.txt
```

### 2. Start the Server

```powershell
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Start the Ship Simulator (New Terminal)

```powershell
cd GhostFleetTracker
python simulator.py
```

### 4. Open the Dashboard

Open your browser to: **http://localhost:8000**

## Project Structure

```
GhostFleetTracker/
├── main.py            # FastAPI server with MQTT + WebSocket
├── simulator.py       # Ship telemetry simulator
├── requirements.txt   # Python dependencies
├── README.md          # This file
└── static/
    └── index.html     # Cyberpunk dashboard frontend
```

## Usage

1. **View Fleet** - All 5 ships appear on the dark map with glowing markers
2. **Track Ships** - Ships move every 3 seconds with updated positions
3. **Select Vessel** - Click on sidebar or map marker to focus on a ship
4. **Monitor Stats** - Stats cards show real-time fleet averages
5. **Watch Trends** - Fuel consumption chart updates live

## Deployment

Since Google Cloud has region restrictions, **Render.com** is the recommended free alternative.

### Option 1: Deploy to Google Cloud Run (Recommended)

1.  **Install & Login**
    - Install Google Cloud SDK.
    - Run: `gcloud auth login`

2.  **Create Project**
    - Run: `gcloud projects create ghost-fleet-tracker-UNIQUE_ID` (replace `UNIQUE_ID` with your name/numbers)
    - Run: `gcloud config set project ghost-fleet-tracker-UNIQUE_ID`

3.  **Deploy**
    - Run: `gcloud run deploy ghost-fleet-tracker --source . --platform managed --allow-unauthenticated`
    - Google Cloud will build the container and give you a public URL.

### Option 2: Deploy to Render (Free Alternative)

1.  **Push to GitHub**
    - Create a new repository on GitHub.
    - Push this project code to it.

2.  **Create Service on Render**
    - Sign up at [dashboard.render.com](https://dashboard.render.com/).
    - Click **New +** -> **Web Service**.
    - Connect your GitHub repository.

## How to Run

### Windows (Automated)
Simply double-click `run.bat` or run `run.ps1` in PowerShell. This will:
1. Install necessary dependencies.
2. Start the `simulator.py` in a separate window.
3. Start the `main.py` (FastAPI) server.

### Linux / macOS
```bash
chmod +x start.sh
./start.sh
```

3.  **Configure Settings**
    - **Name**: `ghost-fleet-tracker`
    - **Runtime**: `Python 3`
    - **Build Command**: `pip install -r requirements.txt`
    - **Start Command**: `./start.sh`
    - **Instance Type**: `Free`

4.  **Deploy**
    - Click **Create Web Service**.

---

## MQTT Topics

| Topic | Description |
|-------|-------------|
| `fleet/sensors/Ship_01` | Telemetry for Ship 01 |
| `fleet/sensors/Ship_02` | Telemetry for Ship 02 |
| `fleet/sensors/Ship_03` | Telemetry for Ship 03 |
| `fleet/sensors/Ship_04` | Telemetry for Ship 04 |
| `fleet/sensors/Ship_05` | Telemetry for Ship 05 |

## Telemetry Payload

```json
{
  "ship_id": "Ship_01",
  "name": "MV Northern Star",
  "type": "Container Ship",
  "timestamp": "2026-02-07T00:30:00Z",
  "position": { "lat": 51.5123, "lng": 3.5456 },
  "speed": 15.5,
  "heading": 45.0,
  "fuel_level": 78.5,
  "status": "active",
  "engine_rpm": 95,
  "water_temp": 18.5
}
```

---

Built with for real-time IoT visualization
