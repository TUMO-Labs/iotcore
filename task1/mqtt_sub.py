import ssl
import paho.mqtt.client as mqtt

BROKER = "YOUR-AWS-ENDPOINT.iot.eu-north-1.amazonaws.com"
PORT = 8883

TOPIC = "iot/task1/chat"

CA_CERT = "PATH_TO_CA_CERT"
CERT = "PATH_TO_CERTIFICATE"
KEY = "PATH_TO_PRIVATE_KEY"


def on_connect(client, userdata, flags, rc):
    print("✅ Subscriber connected:", rc)

    client.subscribe(TOPIC)

    print("📡 Listening on:", TOPIC)


def on_message(client, userdata, msg):
    print("📩 RECEIVED:", msg.payload.decode())


client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.tls_set(
    ca_certs=CA_CERT,
    certfile=CERT,
    keyfile=KEY,
    tls_version=ssl.PROTOCOL_TLSv1_2
)

print("Connecting subscriber...")

client.connect(BROKER, PORT, 60)

client.loop_forever()
