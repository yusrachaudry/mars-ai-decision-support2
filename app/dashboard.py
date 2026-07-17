import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Research Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Mars Mission Research Dashboard")

FILE_NAME = "data/results.csv"

if os.path.exists(FILE_NAME):

    df = pd.read_csv(FILE_NAME)

    st.subheader("Collected Research Data")
    st.dataframe(df)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Participants",
            df["Participant"].nunique()
        )

    with col2:
        st.metric(
            "Total Decisions",
            len(df)
        )

    with col3:
        st.metric(
            "Average Confidence",
            round(df["Confidence"].mean(),1)
        )

    st.markdown("---")

    st.subheader("Scenario Distribution")

    fig = px.bar(
        df["Scenario"].value_counts().reset_index(),
        x="Scenario",
        y="count",
        labels={
            "Scenario":"Scenario",
            "count":"Occurrences"
        },
        title="Emergency Scenarios"
    )

    st.plotly_chart(fig, use_container_width=True)

else:

    st.warning("No research data found.")