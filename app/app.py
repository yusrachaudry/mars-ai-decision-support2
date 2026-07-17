import streamlit as st
import random
import time
st.error("🚨 THIS IS APP.PY")

from logger import save_result
from scenarios import get_random_scenario
from ai_advisor import get_ai_advice
# from dashboard import show_dashboard

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Mars AI Decision Support",
    page_icon="🚀",
    layout="wide"
)

# ---------------------------------------------------
# Session Timer
# ---------------------------------------------------

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

st.title("🚀 Mars AI Decision Support During Simulated Mars Missions")

mission_time = round(time.time() - st.session_state.start_time, 1)

st.metric(
    "⏱ Mission Time (seconds)",
    mission_time
)

st.markdown("---")

# ---------------------------------------------------
# Mission Status
# ---------------------------------------------------

st.header("🛰️ Mission Status")

col1, col2, col3 = st.columns(3)

oxygen = random.randint(70, 100)
power = random.randint(60, 100)
temperature = random.randint(-40, 25)

with col1:
    st.metric("🫁 Oxygen", f"{oxygen}%")

with col2:
    st.metric("🔋 Power", f"{power}%")

with col3:
    st.metric("🌡 Temperature", f"{temperature}°C")

st.markdown("---")

# ---------------------------------------------------
# Participant
# ---------------------------------------------------

participant = st.text_input("Participant ID")

# ---------------------------------------------------
# Scenario
# ---------------------------------------------------

st.header("⚠️ Emergency Scenario")

scenario = get_random_scenario()

st.error(scenario["title"])
st.info(scenario["message"])

st.markdown("---")

# ---------------------------------------------------
# AI Advisor
# ---------------------------------------------------

st.header("🤖 AI Mission Advisor")

if st.button("Ask AI Recommendation"):

    with st.spinner("Consulting Azure OpenAI..."):

        try:

            recommendation = get_ai_advice(
                scenario["title"],
                oxygen,
                power,
                temperature
            )

            st.success(recommendation)

        except Exception as e:

            st.error(f"Azure OpenAI Error:\n\n{e}")

st.markdown("---")

# ---------------------------------------------------
# Decision
# ---------------------------------------------------

decision = st.radio(
    "Choose your action:",
    [
        "Repair",
        "Evacuate",
        "Continue Mission",
        "Wait",
        "Call Mission Control"
    ]
)

confidence = st.slider(
    "How confident are you?",
    0,
    100,
    50
)

# ---------------------------------------------------
# Submit
# ---------------------------------------------------

if st.button("Submit Decision"):

    if participant.strip() == "":
        st.error("Please enter a Participant ID.")

    else:

        decision_time = round(
            time.time() - st.session_state.start_time,
            2
        )

        correct_action = scenario["correct_action"]

        if decision == correct_action:
            accuracy = "Correct"
        else:
            accuracy = "Incorrect"

        save_result(
            participant,
            scenario["title"],
            decision,
            confidence,
            decision_time,
            accuracy
        )

        if accuracy == "Correct":
            st.success("✅ Correct Decision!")
        else:
            st.error(
                f"❌ Incorrect.\n\nCorrect Action: **{correct_action}**"
            )

        st.success("Decision Saved Successfully!")

        # -----------------------------------------
        # Mission Score
        # -----------------------------------------

        score = 0

        if accuracy == "Correct":
            score += 60

        score += confidence * 0.2

        if decision_time <= 10:
            score += 20
        elif decision_time <= 20:
            score += 10

        score = round(score)

        st.markdown("---")

        st.subheader("🚀 Mission Score")

        st.metric(
            "Mission Score",
            f"{score}/100"
        )

# ---------------------------------------------------
# Dashboard (Optional)
# ---------------------------------------------------

# Uncomment ONLY if dashboard.py contains
# a function named show_dashboard()

# st.markdown("---")
# show_dashboard()