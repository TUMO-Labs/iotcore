import ssl
import json
import time
import paho.mqtt.client as mqtt

BROKER = "YOUR-AWS-ENDPOINT.iot.eu-north-1.amazonaws.com"
PORT = 8883

TOPIC = "iot/task1/chat"

CA_CERT = "PATH_TO_CA_CERT"
CERT = "PATH_TO_CERTIFICATE"
KEY = "PATH_TO_PRIVATE_KEY"


client = mqtt.Client()

client.tls_set(
    ca_certs=CA_CERT,
    certfile=CERT,
    keyfile=KEY,
    tls_version=ssl.PROTOCOL_TLSv1_2
)

print("Connecting publisher...")

client.connect(BROKER, PORT, 60)

count = 1

while True:
    message = {
        "task": "task1",
        "message": f"Hello {count}"
    }

    client.publish(TOPIC, json.dumps(message))

    print("📤 SENT:", message)

    count += 1

    time.sleep(2)
