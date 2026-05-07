from flask import Flask
import random

app = Flask(__name__)

@app.route('/')

def home():

    # Random Temperature & Humidity
    temp = random.randint(24, 35)
    hum = random.randint(40, 80)

    html = f"""
    <html>
    <head>
        <title>Temperature Monitor</title>
        <meta http-equiv="refresh" content="3">
    </head>

    <body style="font-family:Arial; text-align:center; margin-top:50px;">

        <h1> DHT Web Server</h1>

        <h2>Temperature: {temp} °C</h2>

        <h2>Humidity: {hum} %</h2>

    </body>
    </html>
    """

    return html

if __name__ == "__main__":

    print("Server Running...")
    print("Open Browser:")
    print("http://127.0.0.1:5050")

    app.run(host="0.0.0.0", port=500)