# Smart Prepaid Energy Meter Monitoring and Billing System

## Overview

This project is a Smart Prepaid Energy Meter Monitoring and Billing System developed using Flask, Firebase Realtime Database, Python, ESP8266, and IoT technologies.

The system provides separate Admin and Consumer dashboards for monitoring electricity consumption, updating tariffs, controlling relays remotely, managing prepaid recharges, generating billing information, and sending SMS notifications.

A graphical dashboard displays real-time energy meter parameters such as voltage, current, power, energy consumption, and remaining balance.

---

# System Architecture

```text
Consumer Meter
      │
      ▼
ESP8266 / IoT Device
      │
      ▼
Firebase Realtime Database
      │
 ┌────┴────┐
 ▼         ▼
Admin     Consumer
Dashboard Dashboard
      │
      ▼
SMS Notification Service
```

---

# Features

## Admin Dashboard

* Secure Login Authentication
* Real-Time Meter Monitoring
* Dynamic Tariff Update
* Recharge Balance Management
* Relay ON/OFF Control
* Billing Generation
* SMS Alerts

## Consumer Dashboard

* View Current Balance
* View Energy Consumption
* Monitor Voltage and Current
* View Power Usage
* Check Tariff Information
* Real-Time Dashboard Updates

---

# Graph-Based Monitoring

The dashboard displays live graphs for:

### Voltage Trend

```text
Voltage (V)
240 |                 *
235 |              *     *
230 |         *            *
225 |      *
220 |  *
     -------------------------
      Time →
```

### Current Trend

```text
Current (A)
5 |
4 |              *
3 |         *
2 |    *
1 | *
  -------------------------
      Time →
```

### Power Consumption

```text
Power (W)
1200 |              *
1000 |          *
 800 |      *
 600 |   *
      -------------------------
          Time →
```

### Balance Monitoring

```text
Balance (₹)
500 | *
400 |    *
300 |       *
200 |          *
100 |             *
     -------------------------
         Time →
```

---

# Technology Stack

## Frontend

* HTML
* CSS
* JavaScript
* Chart.js

## Backend

* Python
* Flask

## Database

* Firebase Realtime Database

## IoT Platform

* ESP8266 NodeMCU
* Arduino IDE

## Notification Service

* SMS Gateway API

---

# Project Structure

```text
Smart-Energy-Meter/
│
├── app.py
├── firebase_config.py
├── billing_service.py
├── sms_service.py
├── .env
│
├── templates/
│   ├── login.html
│   ├── admin_dashboard.html
│   └── consumer_dashboard.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── charts/
│
└── README.md
```

---

# Login Credentials

Credentials are stored securely using environment variables.

```env
ADMIN_USER=admin
ADMIN_PASS=admin123

USER=consumer
PASS=consumer123
```

---

# Firebase Database Structure

```text
root
│
├── control
│   ├── tariff
│   └── relay
│
├── meter
│   ├── voltage
│   ├── current
│   ├── power
│   ├── energy
│   ├── balance
│   └── cost
│
└── billing
```

---

# API Functions

## Read Live Data

```http
GET /api/data
```

Returns complete meter information from Firebase.

---

## Update Tariff

```http
POST /update_tariff
```

Updates unit tariff value and sends SMS notification.

---

## Recharge Balance

```http
POST /recharge
```

Adds recharge amount to consumer balance.

---

## Relay Control

```http
GET /relay_on
GET /relay_off
```

Controls electrical load remotely.

---

## Billing Update

```http
GET /billing
```

Generates and updates billing records.

---

# Working Principle

1. ESP8266 collects meter data.
2. Data is uploaded to Firebase.
3. Flask retrieves live data from Firebase.
4. Dashboard displays values and graphs.
5. Admin updates tariff or recharge amount.
6. Changes are synchronized instantly.
7. Relay control commands are sent to ESP8266.
8. SMS notifications are generated automatically.
9. Billing records are updated periodically.

---

# Applications

* Smart Energy Metering
* Prepaid Electricity Systems
* Industrial Energy Monitoring
* Remote Load Management
* Smart Home Automation
* Utility Billing Platforms
* IoT Energy Analytics

---

# Future Enhancements

* Mobile Application
* QR Code Recharge
* Online Payment Gateway
* AI-Based Energy Prediction
* Monthly PDF Bills
* Email Notifications
* Multi-Consumer Management
* Energy Usage Forecast Graphs

---

# Author

Gokul M

Electrical and Electronics Engineering

Skills: Embedded Systems, IoT, ESP8266, Firebase, Python, Flask, Arduino, Energy Metering

---

# License

This project is developed for educational, research, and demonstration purposes.
