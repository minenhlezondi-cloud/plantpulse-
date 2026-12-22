import csv

# PlantPulse detector: flags machines with unusual readings.
# Simulated data only. Not a validated failure-prediction or safety system.

VIBRATION_LIMIT = 3.0
TEMPERATURE_LIMIT = 70.0


def load_readings(filename):
    """Read the CSV file and return a list of readings."""
    readings = []
    with open(filename) as f:
        for row in csv.DictReader(f):
            readings.append({
                "machine": row["machine"],
                "step": int(row["step"]),
                "vibration": float(row["vibration_mm_s"]),
                "temperature": float(row["temperature_c"]),
            })
    return readings


def find_alerts(readings):
    """Return a list of readings that break a limit."""
    alerts = []
    for r in readings:
        if r["vibration"] > VIBRATION_LIMIT or r["temperature"] > TEMPERATURE_LIMIT:
            alerts.append(r)
    return alerts


def main():
    readings = load_readings("sensor_data.csv")
    alerts = find_alerts(readings)

    counts = {}
    for a in alerts:
        counts[a["machine"]] = counts.get(a["machine"], 0) + 1

    print("Total alerts:", len(alerts))
    for machine, count in counts.items():
        print(machine, "raised", count, "alerts")


if __name__ == "__main__":
    main()