import time
import random
import requests

# ThingSpeak Write API Key
API_KEY = "5Y7SRRDU0TKKMT8J"

print("Sending Random Sensor Data to ThingSpeak...\n")

while True:

    # Random Values
    temp = random.randint(24, 35)
    hum = random.randint(40, 80)

    # Send Data to ThingSpeak
    response = requests.post(
        "https://api.thingspeak.com/update",
        data={
            "api_key": API_KEY,
            "field1": temp,
            "field2": hum
        }
    )

    print(f"Temperature = {temp}°C")
    print(f"Humidity    = {hum}%")
    print("Uploaded to ThingSpeak\n")

    # Wait 15 seconds (ThingSpeak minimum recommended delay)
    time.sleep(15)