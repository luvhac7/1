import time
import json
import random
import requests
import paho.mqtt.client as mqtt

# ThingSpeak Write API Key
API_KEY = "5Y7SRRDU0TKKMT8J"

# MQTT Setup
BROKER = "localhost"
TOPIC = "sensor/dht11"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

print("DHT11 MQTT + ThingSpeak Started...\n")

# Initial Sensor Values
temp = 28
hum = 60

while True:

    # Simulated Temperature & Humidity
    temp += random.choice([-1, 0, 1])
    hum += random.choice([-1, 0, 1])

    # Limit Values
    temp = max(24, min(temp, 36))
    hum = max(40, min(hum, 80))

    # JSON Data
    data = {
        "temperature": temp,
        "humidity": hum
    }

    # Publish to MQTT Broker
    client.publish(TOPIC, json.dumps(data))

    # Print on Raspberry Pi Console
    print("Published:", data)

    # Upload to ThingSpeak
    response = requests.post(
        "https://api.thingspeak.com/update",
        data={
            "api_key": API_KEY,
            "field1": temp,
            "field2": hum
        }
    )

    if response.status_code == 200:
        print("Uploaded to ThingSpeak\n")
    else:
        print("Upload Failed\n")

    # Wait 5 Seconds
    time.sleep(5)