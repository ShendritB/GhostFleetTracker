if [ -z "$MQTT_PREFIX" ]; then
    export MQTT_PREFIX="fleet_$(cat /dev/urandom | tr -dc 'a-z0-9' | fold -w 8 | head -n 1)"
    echo "[System] Generated unique MQTT_PREFIX: $MQTT_PREFIX"
fi

python simulator.py &

uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}
