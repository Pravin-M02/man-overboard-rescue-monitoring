# Man Overboard Rescue Monitoring System

## Project Overview

The Man Overboard Rescue Monitoring System is an IoT-based maritime safety project designed to detect a person falling overboard from a ship or boat.

The system uses a wearable sensor system to continuously monitor:

- ❤️ Heart Rate
- 💧 Humidity / Water Contact

Sensor information is transmitted using LoRa technology.

The system analyzes the sensor values and generates an emergency alert when abnormal heart rate and water immersion are detected together.

This approach helps reduce false alarms and allows the crew to respond quickly.

---

## Problem Statement

Man-overboard accidents are one of the major causes of fatalities in maritime environments.

A major challenge during such emergencies is the occurrence of false alarms. False alarms can delay the crew's response and reduce the possibility of successfully locating and rescuing the person.

---

## Proposed Solution

The proposed system uses a wearable sensor watch containing:

- Heart Rate Sensor
- Humidity / Moisture Sensor
- LoRa Wireless Communication

The system continuously monitors the person's condition.

An emergency alert is generated when:

```text
Heart Rate < 40 BPM
OR
Heart Rate > 140 BPM

             Heart Rate
                  │
                  ▼
          ┌───────────────┐
          │ Abnormal HR?  │
          └───────┬───────┘
                  │
                  ▼
            Humidity Sensor
                  │
                  ▼
          ┌───────────────┐
          │ Water Contact?│
          └───────┬───────┘
                  │
                  ▼
       Both Conditions True?
                  │
            ┌─────┴─────┐
            │           │
           YES          NO
            │           │
            ▼           ▼
        🚨 ALERT      NORMAL
            │
            ▼
       📡 LoRa Signal
            │
            ▼
       🛟 Rescue Team

**Features include:

Real-time heart-rate simulation
Real-time humidity simulation
Live circuit diagram
LoRa communication simulation
Emergency detection
Rescue-system status
False-alarm testing
Sensor data logging
Multiple test scenarios
Start/Stop monitoring