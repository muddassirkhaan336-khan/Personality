import streamlit as st
import pandas as pd
import joblib

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI Personality Analysis",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# LOAD MODEL
# ==========================================

model = joblib.load("personality_model.pkl")

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color:#f5f7fa;
}

.title {
    text-align:center;
    color:#1f4e79;
    font-size:48px;
    font-weight:bold;
}

.subtitle {
    text-align:center;
    color:gray;
    font-size:20px;
}

.result-box {
    background:#e8f5e9;
    padding:25px;
    border-radius:15px;
    border-left:8px solid green;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.markdown(
    "<div class='title'>🧠 AI Personality Analysis System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Behaviour • Personality • Career Insights</div>",
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("📊 Personality Assessment")

exercise = st.sidebar.slider("Exercise",1,5,3)
reading = st.sidebar.slider("Reading",1,5,3)
socializing = st.sidebar.slider("Socializing",1,5,3)
leadership = st.sidebar.slider("Leadership",1,5,3)
planning = st.sidebar.slider("Planning",1,5,3)
risk = st.sidebar.slider("Risk Taking",1,5,3)
creativity = st.sidebar.slider("Creativity",1,5,3)
confidence = st.sidebar.slider("Confidence",1,5,3)
teamwork = st.sidebar.slider("Teamwork",1,5,3)
stress = st.sidebar.slider("Stress Handling",1,5,3)
communication = st.sidebar.slider("Communication",1,5,3)
empathy = st.sidebar.slider("Empathy",1,5,3)
adaptability = st.sidebar.slider("Adaptability",1,5,3)
decision = st.sidebar.slider("Decision Making",1,5,3)
goal = st.sidebar.slider("Goal Setting",1,5,3)

analyse = st.sidebar.button("🚀 Analyse Personality")

# ==========================================
# PREDICTION
# ==========================================

if analyse:

    data = pd.DataFrame([[
        exercise,
        reading,
        socializing,
        leadership,
        planning,
        risk,
        creativity,
        confidence,
        teamwork,
        stress,
        communication,
        empathy,
        adaptability,
        decision,
        goal
    ]], columns=[
        'Exercise',
        'Reading',
        'Socializing',
        'Leadership',
        'Planning',
        'RiskTaking',
        'Creativity',
        'Confidence',
        'Teamwork',
        'StressHandling',
        'Communication',
        'Empathy',
        'Adaptability',
        'DecisionMaking',
        'GoalSetting'
    ])

    prediction = model.predict(data)[0]

    # ======================================
    # CAREERS
    # ======================================

    if prediction == "Natural Leader":

        careers = [
            "Project Manager",
            "Business Manager",
            "Team Lead"
        ]

    elif prediction == "Creative Innovator":

        careers = [
            "Graphic Designer",
            "UX Designer",
            "Content Creator"
        ]

    elif prediction == "Social Connector":

        careers = [
            "Marketing Specialist",
            "Sales Manager",
            "Human Resources"
        ]

    elif prediction == "Strategic Thinker":

        careers = [
            "Data Scientist",
            "Business Analyst",
            "Software Engineer"
        ]

    else:

        careers = [
            "Administrator",
            "Coordinator",
            "Operations Officer"
        ]

    # ======================================
    # SCORES
    # ======================================

    leadership_score = leadership * 20
    creativity_score = creativity * 20
    confidence_score = confidence * 20
    communication_score = communication * 20
    discipline_score = planning * 20
    teamwork_score = teamwork * 20
    empathy_score = empathy * 20

    # ======================================
    # METRICS
    # ======================================

    m1,m2,m3,m4 = st.columns(4)

    m1.metric("Leadership",f"{leadership_score}%")
    m2.metric("Creativity",f"{creativity_score}%")
    m3.metric("Confidence",f"{confidence_score}%")
    m4.metric("Discipline",f"{discipline_score}%")

    st.divider()

    # ======================================
    # MAIN DASHBOARD
    # ======================================

    col1,col2 = st.columns([1,1])

    with col1:

        st.markdown(
            f"""
            <div class='result-box'>
            <h2>Predicted Personality</h2>
            <h1>{prediction}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.subheader("📈 Personality Scores")

        st.write("Leadership")
        st.progress(leadership_score)

        st.write("Creativity")
        st.progress(creativity_score)

        st.write("Confidence")
        st.progress(confidence_score)

        st.write("Communication")
        st.progress(communication_score)

        st.write("Discipline")
        st.progress(discipline_score)

        st.write("Teamwork")
        st.progress(teamwork_score)

        st.write("Empathy")
        st.progress(empathy_score)

    st.divider()

    # ======================================
    # STRENGTHS
    # ======================================

    col3,col4 = st.columns(2)

    with col3:

        st.subheader("✅ Strengths")

        if leadership >= 4:
            st.success("Leadership")

        if creativity >= 4:
            st.success("Creativity")

        if planning >= 4:
            st.success("Strategic Planning")

        if teamwork >= 4:
            st.success("Team Collaboration")

        if empathy >= 4:
            st.success("Empathy")

    with col4:

        st.subheader("⚡ Areas For Improvement")

        if communication < 3:
            st.warning("Communication Skills")

        if confidence < 3:
            st.warning("Confidence Building")

        if risk < 3:
            st.warning("Risk Taking")

        if leadership < 3:
            st.warning("Leadership Development")

    st.divider()

    # ======================================
    # CAREERS
    # ======================================

    st.subheader("💼 Recommended Careers")

    c1,c2,c3 = st.columns(3)

    if len(careers) >= 1:
        c1.success(careers[0])

    if len(careers) >= 2:
        c2.success(careers[1])

    if len(careers) >= 3:
        c3.success(careers[2])

    st.divider()

    # ======================================
    # SUMMARY
    # ======================================

    st.subheader("📝 Personality Summary")

    st.info(
        f"""
        Based on the assessment, you demonstrate characteristics of a
        **{prediction}**.

        Your leadership, creativity, communication and behavioural
        traits were analysed to generate this personality profile
        and career recommendation.
        """
    )

else:

    st.info(
        "👈 Complete the Personality Assessment from the sidebar and click 'Analyse Personality'."
    )