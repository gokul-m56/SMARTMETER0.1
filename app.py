from flask import Flask,render_template,request,redirect,session,jsonify
import os
from dotenv import load_dotenv

from firebase_config import database
from sms_service import send_sms
from billing_service import update_billing

load_dotenv()

app=Flask(__name__)
app.secret_key="secret123"
ADMIN_USER = os.getenv("ADMIN_USER")
ADMIN_PASS = os.getenv("ADMIN_PASS")

USER = os.getenv("USER")
PASS = os.getenv("PASS")


@app.route("/")
def login():

    return render_template("login.html")



@app.route("/login",methods=["POST"])
def do_login():

    u=request.form["username"]
    p=request.form["password"]

    if u==ADMIN_USER and p==ADMIN_PASS:

        session["admin"]=True
        return redirect("/admin")

    if u==USER and p==PASS:

        session["user"]=True
        return redirect("/consumer")

    return "Invalid"



@app.route("/admin")
def admin():

    return render_template("admin_dashboard.html")



@app.route("/consumer")
def consumer():

    return render_template("consumer_dashboard.html")



@app.route("/api/data")
def api():

    data=database.get()

    return jsonify(data)



@app.route("/update_tariff",methods=["POST"])
def tariff():

    t=float(request.form["tariff"])

    database.child("control").update({
        "tariff":t
    })

    send_sms(f"Tariff updated ₹{t}/unit")

    return redirect("/admin")



@app.route("/recharge",methods=["POST"])
def recharge():

    amount=float(request.form["amount"])

    data=database.get()

    balance=data["meter"]["balance"]

    new_balance=balance+amount

    database.child("meter").update({
        "balance":new_balance
    })

    send_sms(f"Recharge successful ₹{amount}")

    return redirect("/admin")



@app.route("/relay_on")
def relay_on():

    database.child("control").update({
        "relay":1
    })

    return redirect("/admin")



@app.route("/relay_off")
def relay_off():

    database.child("control").update({
        "relay":0
    })

    return redirect("/admin")



@app.route("/billing")
def billing():

    update_billing()

    return "billing updated"



@app.route("/logout")
def logout():

    session.clear()
    return redirect("/")



if __name__=="__main__":

    app.run(debug=True)