import streamlit as st
from questions.relationships import RELATIONSHIP_QUESTIONS
from logic.evaluate import evaluate_relationship

st.title("Relationship Failure Forecast")

responses = {"load": [], "signal": [], "feedback": [], "incentives": []}

for section, qs in RELATIONSHIP_QUESTIONS.items():
    st.subheader(section.capitalize())
    for q in qs:
        answer = st.slider(q, 0, 4, 2)
        responses[section].append(answer)

if st.button("Analyze"):
    result = evaluate_relationship(responses)

    st.markdown("### Results")
    st.write("**Missing variable:**", result["missing_variable"])
    st.write("**Distortion:**", result["distortion"])
    st.write("**Smallest lever:**", result["lever"])
    st.write("**Predicted risk level:**", result["risk"])
