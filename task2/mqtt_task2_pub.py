import ssl
import json
import time
import paho.mqtt.client as mqtt

BROKER = "d03623713dvuzzwj1fh64-ats.iot.eu-north-1.amazonaws.com"
PORT = 8883

TOPIC = "iot/task2/s3log"

CA_CERT = "AmazonRootCA1.pem"

CERT = "f1c2ac5082bb3d8116d369e86594be92e3846d6caff781fafe7b1ecb1632c4db-certificate.pem.crt"

KEY = "f1c2ac5082bb3d8116d369e86594be92e3846d6caff781fafe7b1ecb1632c4db-private.pem.key"


client = mqtt.Client()

client.tls_set(
    ca_certs=CA_CERT,
    certfile=CERT,
    keyfile=KEY,
    tls_version=ssl.PROTOCOL_TLSv1_2
)

client.connect(BROKER, PORT, 60)

count = 1

while True:

    message = {
        "device": "sensor1",
        "temperature": 20 + count
    }

    client.publish(TOPIC, json.dumps(message))

    print("📤 SENT:", message)

    count += 1

    time.sleep(5)
