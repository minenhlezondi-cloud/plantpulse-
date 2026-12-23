# PlantPulse

AI-powered equipment monitoring and predictive maintenance, using simulated data.

![PlantPulse dashboard]open(dashboard.png)

## What it does

- Simulates sensor readings (vibration, temperature, speed) for five industrial machines.
- Detects unusual readings using simple limits.
- Reports which machines raised alerts.

## How to run it

1. Run python3 simulate.py to create sensor_data.csv.
2. Run python3 detect.py to see which machines raised alerts.

## Important

This project uses simulated data only. It is a learning prototype, not a validated failure-prediction or safety system.

## Built with AI

I built this project with help from an AI assistant. I wrote and tested the thresholds myself and can explain how each part works.

## Next steps

- A Streamlit dashboard with live charts.
- A machine-learning anomaly detector.
- An AI assistant that explains alerts in plain language.