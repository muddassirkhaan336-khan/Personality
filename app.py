import streamlit as st
import pandas as pd
import joblib

model = joblib.load("personality_model.pkl")

st.title("AI Personality Analysis System")

exercise = st.slider("Exercise",1,5,3)
reading = st.slider("Reading",1,5,3)
socializing = st.slider("Socializing",1,5,3)
leadership = st.slider("Leadership",1,5,3)
planning = st.slider("Planning",1,5,3)
risk = st.slider("Risk Taking",1,5,3)
creativity = st.slider("Creativity",1,5,3)
confidence = st.slider("Confidence",1,5,3)
teamwork = st.slider("Teamwork",1,5,3)
stress = st.slider("Stress Handling",1,5,3)
communication = st.slider("Communication",1,5,3)
empathy = st.slider("Empathy",1,5,3)
adaptability = st.slider("Adaptability",1,5,3)
decision = st.slider("Decision Making",1,5,3)
goal = st.slider("Goal Setting",1,5,3)

if st.button("Analyse Personality"):

    data = pd.DataFrame([[
        exercise, reading, socializing, leadership,
        planning, risk, creativity, confidence,
        teamwork, stress, communication,
        empathy, adaptability, decision, goal
    ]], columns=[
        'Exercise','Reading','Socializing','Leadership',
        'Planning','RiskTaking','Creativity','Confidence',
        'Teamwork','StressHandling','Communication',
        'Empathy','Adaptability','DecisionMaking',
        'GoalSetting'
    ])

    prediction = model.predict(data)[0]

    st.success(f"Personality Type: {prediction}")