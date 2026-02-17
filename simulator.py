"""
Ghost Fleet Tracker - Ship Simulator
Publishes random telemetry for 5 ships every 3 seconds
"""

import os
import json
import random
import time
import math
from datetime import datetime, timezone
import paho.mqtt.client as mqtt

MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
MQTT_PREFIX = os.getenv("MQTT_PREFIX", "fleet")
MQTT_TOPIC_BASE = f"{MQTT_PREFIX}/sensors"
PUBLISH_INTERVAL = 3

SHIPS = {
    "Ship_01": {
        "name": "MV Northern Star",
        "type": "Container Ship",
        "base_lat": 51.5,  
        "base_lng": 3.5,
        "heading": 45,
    },
    "Ship_02": {
        "name": "SS Pacific Voyager",
        "type": "Bulk Carrier",
        "base_lat": 35.0,
        "base_lng": -140.0,
        "heading": 270,
    },
    "Ship_03": {
        "name": "MV Atlantic Guardian",
        "type": "Tanker",
        "base_lat": 40.0,   
        "base_lng": -30.0,
        "heading": 180,
    },
    "Ship_04": {
        "name": "SS Indian Trader",
        "type": "Container Ship",
        "base_lat": 12.0,   
        "base_lng": 75.0,
        "heading": 90,
    },
    "Ship_05": {
        "name": "MV Mediterranean Swift",
        "type": "Cargo Ship",
        "base_lat": 36.0,
        "base_lng": 14.0,
        "heading": 135,
    },
}

ship_state = {}

def init_ships():
    """Initialize ship positions and states"""
    for ship_id, config in SHIPS.items():
        ship_state[ship_id] = {
            "lat": config["base_lat"] + random.uniform(-2, 2),
            "lng": config["base_lng"] + random.uniform(-2, 2),
            "speed": random.uniform(12, 18),
            "fuel": random.uniform(60, 95),
            "heading": config["heading"],
        }

def update_ship_position(ship_id: str):
    """Update ship position based on heading and speed"""
    state = ship_state[ship_id]
    
    heading_rad = math.radians(state["heading"])
    speed_factor = state["speed"] / 1000 
    
    state["lat"] += math.cos(heading_rad) * speed_factor * random.uniform(0.8, 1.2)
    state["lng"] += math.sin(heading_rad) * speed_factor * random.uniform(0.8, 1.2)
    
    state["speed"] = max(5, min(25, state["speed"] + random.uniform(-1, 1)))
    state["heading"] = (state["heading"] + random.uniform(-5, 5)) % 360
    
    state["fuel"] -= random.uniform(0.1, 0.3)
    if state["fuel"] <= 10:
        state["fuel"] = random.uniform(85, 100)
    state["fuel"] = min(100, state["fuel"])
    
    return state

def generate_telemetry(ship_id: str) -> dict:
    """Generate telemetry data for a ship"""
    config = SHIPS[ship_id]
    state = update_ship_position(ship_id)
    
    return {
        "ship_id": ship_id,
        "name": config["name"],
        "type": config["type"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "position": {
            "lat": round(state["lat"], 6),
            "lng": round(state["lng"], 6),
        },
        "speed": round(state["speed"], 1),
        "heading": round(state["heading"], 1),
        "fuel_level": round(state["fuel"], 1),
        "status": "active",
        "engine_rpm": random.randint(80, 120),
        "water_temp": round(random.uniform(15, 25), 1),
    }

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"[Simulator] Connected to MQTT broker: {MQTT_BROKER}")

def on_publish(client, userdata, mid, reason_code, properties):
    pass 

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_publish = on_publish

def main():
    print("=" * 60)
    print("  GHOST FLEET TRACKER - Ship Simulator")
    print("=" * 60)
    print(f"  Broker: {MQTT_BROKER}:{MQTT_PORT}")
    print(f"  Topic: {MQTT_TOPIC_BASE}/Ship_XX")
    print(f"  Interval: {PUBLISH_INTERVAL} seconds")
    print(f"  Ships: {len(SHIPS)}")
    print("=" * 60)
    
    init_ships()
    
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    client.loop_start()
    
    try:
        while True:
            for ship_id in SHIPS:
                telemetry = generate_telemetry(ship_id)
                topic = f"{MQTT_TOPIC_BASE}/{ship_id}"
                payload = json.dumps(telemetry)
                
                client.publish(topic, payload)
                print(f"[{ship_id}] Lat: {telemetry['position']['lat']:.4f}, "
                      f"Lng: {telemetry['position']['lng']:.4f}, "
                      f"Speed: {telemetry['speed']:.1f} kn, "
                      f"Fuel: {telemetry['fuel_level']:.1f}%")
            
            print("-" * 60)
            time.sleep(PUBLISH_INTERVAL)
            
    except KeyboardInterrupt:
        print("\n[Simulator] Shutting down...")
    finally:
        client.loop_stop()
        client.disconnect()

if __name__ == "__main__":
    main()
