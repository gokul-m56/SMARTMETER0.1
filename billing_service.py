from firebase_config import database
from sms_service import send_sms

def update_billing():

    data=database.get()

    energy=data["meter"]["energy"]
    tariff=data["control"]["tariff"]

    bill=energy*tariff

    database.child("meter").update({
        "bill":round(bill,3)
    })

    balance=data["meter"]["balance"]-bill

    database.child("meter").update({
        "balance":round(balance,2)
    })


    if balance<10:

        send_sms("Low balance alert ⚡ Recharge soon")


    if balance<=0:

        database.child("control").update({
            "relay":0
        })

        send_sms("Power disconnected due to low balance")