"""
Ghost Fleet Tracker - FastAPI Server
Real-time IoT dashboard with MQTT and WebSocket integration
"""

import os
import asyncio
import json
import threading
from contextlib import asynccontextmanager
from typing import Set

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import paho.mqtt.client as mqtt

MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_PREFIX = os.getenv("MQTT_PREFIX", "fleet")
MQTT_TOPIC = f"{MQTT_PREFIX}/sensors/#"
print(f"[Configuration] using MQTT Topic: {MQTT_TOPIC}")

main_loop = None

class ConnectionManager:
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
        print(f"[WS] Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
        print(f"[WS] Client disconnected. Total: {len(self.active_connections)}")

    async def broadcast(self, message: str):
        disconnected = set()
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                disconnected.add(connection)
        for conn in disconnected:
            self.active_connections.discard(conn)

manager = ConnectionManager()

fleet_data = {}

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"[MQTT] Connected to {MQTT_BROKER} with result: {reason_code}")
    client.subscribe(MQTT_TOPIC)
    print(f"[MQTT] Subscribed to {MQTT_TOPIC}")

def on_message(client, userdata, msg):
    global main_loop
    try:
        payload = json.loads(msg.payload.decode())
        ship_id = payload.get("ship_id", "unknown")
        fleet_data[ship_id] = payload
        
        if main_loop is not None:
            asyncio.run_coroutine_threadsafe(
                manager.broadcast(json.dumps(payload)),
                main_loop
            )
    except Exception as e:
        print(f"[MQTT] Error processing message: {e}")

mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message

@asynccontextmanager
async def lifespan(app: FastAPI):
    global main_loop
    main_loop = asyncio.get_running_loop()
    
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
    mqtt_client.loop_start()
    print("[Server] MQTT client started")
    yield

    mqtt_client.loop_stop()
    mqtt_client.disconnect()
    print("[Server] MQTT client stopped")

app = FastAPI(
    title="Ghost Fleet Tracker",
    description="Real-time IoT Dashboard for Global Cargo Fleet",
    lifespan=lifespan
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.get("/api/fleet")
async def get_fleet():
    """Get current status of all ships"""
    return {"ships": list(fleet_data.values()), "count": len(fleet_data)}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        if fleet_data:
            for ship_data in fleet_data.values():
                await websocket.send_text(json.dumps(ship_data))
        
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)