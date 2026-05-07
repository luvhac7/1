import time
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# Gmail Details
EMAIL = "luv180904@gmail.com"
PASS = "dxxw cuts vzqc tayw"

# Receiver Email
TO = "luv180904@gmail.com"

while True:

    # Current Time
    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    # Email Body
    body = f"""
Object detected by IR sensor!

Detection Time:
{current_time}
"""

    # Create Email
    msg = MIMEText(body)

    msg["Subject"] = "IR Alert"
    msg["From"] = EMAIL
    msg["To"] = TO

    # Send Email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, PASS)
        server.send_message(msg)

    print("Alert Email Sent at", current_time)

    # Wait 20 seconds
    time.sleep(1)
