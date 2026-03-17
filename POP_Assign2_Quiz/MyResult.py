import streamlit as st
import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ANSWER_FILE = os.path.join(BASE_DIR, "Answers.txt")

st.title("📊 Quiz Results Analysis")

if not os.path.exists(ANSWER_FILE):
    st.warning("No results yet")
    st.stop()

data = pd.read_csv(
    ANSWER_FILE,
    header=None,
    names=["Name", "Q1", "Q2", "Q3", "Q4", "Score"]
)

st.write("### Participant Data")
st.dataframe(data)

# Statistics
average = np.mean(data["Score"])
median = np.median(data["Score"])
highest = np.max(data["Score"])
lowest = np.min(data["Score"])

st.write("### Statistics")
st.write(f"Average: {average}")
st.write(f"Median: {median}")
st.write(f"Mean: {average}")
st.write(f"Highest Score: {highest}")
st.write(f"Lowest Score: {lowest}")

# Total marks per question
st.write("### Total Marks Per Question")
st.write("Q1:", data["Q1"].sum())
st.write("Q2:", data["Q2"].sum())
st.write("Q3:", data["Q3"].sum())
st.write("Q4:", data["Q4"].sum())

# Chart (no matplotlib needed)
st.bar_chart(data.set_index("Name")["Score"])

# Quit button
if st.button("Quit"):
    st.stop()
