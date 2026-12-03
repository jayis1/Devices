"""Optional MQTT-to-HTTP bridge; requires broker TLS and scoped credentials."""
import json, os
import paho.mqtt.client as mqtt
import urllib.request

BROKER = os.environ['CIVICBOARD_MQTT_HOST']
SITE = os.environ['CIVICBOARD_SITE_ID']
API = os.environ.get('CIVICBOARD_API_URL', 'http://127.0.0.1:8000/v1/events')

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe(f'civicboard/v1/{SITE}/events', qos=1)

def on_message(client, userdata, msg):
    if len(msg.payload) > 1024:
        return
    try:
        value = json.loads(msg.payload)
        body = json.dumps(value).encode()
        req = urllib.request.Request(API, body, {'Content-Type': 'application/json'}, method='POST')
        with urllib.request.urlopen(req, timeout=3) as response:
            response.read()
    except (ValueError, OSError):
        return

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(os.environ['CIVICBOARD_MQTT_USER'], os.environ['CIVICBOARD_MQTT_PASSWORD'])
client.tls_set(ca_certs=os.environ['CIVICBOARD_MQTT_CA'])
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, 8883, 60)
client.loop_forever()
