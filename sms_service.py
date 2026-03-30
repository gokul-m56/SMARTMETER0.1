from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

sid=os.getenv("TWILIO_SID")
token=os.getenv("TWILIO_TOKEN")

phone=os.getenv("TWILIO_PHONE")
consumer=os.getenv("CONSUMER_PHONE")

client=Client(sid,token)


def send_sms(msg):

    client.messages.create(
        body=msg,
        from_=phone,
        to=consumer
    )