import random
import csv

# PlantPulse: simulated sensor data for industrial machines.
# This is simulated data for learning. It is not a validated
# failure-prediction or safety system.

MACHINES = ["Motor-1", "Motor-2", "Pump-1", "Pump-2", "Compressor-1"]
READINGS_PER_MACHINE = 100


def make_reading(machine, step, faulty):
    """Make one fake sensor reading for a machine."""
    vibration = random.gauss(2.0, 0.3)
    temperature = random.gauss(60, 3)
    speed = random.gauss(1500, 20)

    # A faulty machine slowly gets worse near the end.
    if faulty and step > 70:
        vibration += (step - 70) * 0.15
        temperature += (step - 70) * 0.8

    return {
        "machine": machine,
        "step": step,
        "vibration_mm_s": round(vibration, 2),
        "temperature_c": round(temperature, 1),
        "speed_rpm": round(speed),
    }


def main():
    random.seed(42)
    rows = []
    for machine in MACHINES:
        faulty = machine in ("Pump-2", "Motor-1")
        for step in range(READINGS_PER_MACHINE):
            rows.append(make_reading(machine, step, faulty))

    with open("sensor_data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("Saved", len(rows), "readings to sensor_data.csv")


if __name__ == "__main__":
    main()