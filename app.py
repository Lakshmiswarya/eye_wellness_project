import streamlit as st
from eye_tracking import start_eye_tracking
from wellness_llm import get_wellness_advice

st.title("👁️ Biometric Eye Wellness System")

st.write("Monitor your eye health in real-time")

if st.button("Start Monitoring"):
    start_eye_tracking()

status = st.selectbox(
    "Simulate Eye Condition",
    ["Normal", "Low blink rate", "High strain"]
)

if st.button("Get Advice"):
    advice = get_wellness_advice(status)
    st.write("💡 Advice:")
    st.write(advice)