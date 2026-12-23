import pandas as pd
import streamlit as st

# PlantPulse dashboard: simulated data only.
# Not a validated failure-prediction or safety system.

VIBRATION_LIMIT = 3.0
TEMPERATURE_LIMIT = 70.0

st.title("PlantPulse")
st.caption("Equipment monitoring using simulated data")

data = pd.read_csv("sensor_data.csv")

data["alert"] = (
    (data["vibration_mm_s"] > VIBRATION_LIMIT)
    | (data["temperature_c"] > TEMPERATURE_LIMIT)
)

st.subheader("Machine status")
for machine in data["machine"].unique():
    machine_data = data[data["machine"] == machine]
    alerts = int(machine_data["alert"].sum())
    if alerts > 5:
        st.error(machine + ": " + str(alerts) + " alerts. Needs attention.")
    elif alerts > 0:
        st.warning(machine + ": " + str(alerts) + " alerts. Keep an eye on it.")
    else:
        st.success(machine + ": healthy")

st.subheader("Sensor trends")
choice = st.selectbox("Choose a machine", data["machine"].unique())
chosen = data[data["machine"] == choice].set_index("step")

st.write("Vibration (mm/s)")
st.line_chart(chosen["vibration_mm_s"])
st.write("Temperature (C)")
st.line_chart(chosen["temperature_c"])