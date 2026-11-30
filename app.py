import streamlit as st
import pickle
import pandas as pd
import numpy as np

@st.cache_resource
def load_model():
    with open('pipe.pkl', 'rb') as f:
        return pickle.load(f)

pipe = load_model()
# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="IPL | Match Predictor",
    page_icon="🏏",
    layout="wide"
)

# ---------------- AESTHETIC CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp {
    background: #F5F3EC;
    color: #24352C;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #344E41 !important;
}

.hero {
    background: linear-gradient(135deg, #344E41, #588157);
    padding: 38px 40px;
    border-radius: 25px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #F5F3EC !important;
    font-size: 45px !important;
    margin: 0;
}

.hero p {
    color: #DADBCA;
    font-size: 15px;
}

.hero-tag {
    color: #DADBCA;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 700;
}

.section-card {
    background: #FFFEFA;
    border: 1px solid #E2E2D5;
    padding: 25px;
    border-radius: 22px;
    margin: 10px 0 20px;
}

.section-label {
    font-size: 12px;
    font-weight: 700;
    color: #588157;
    letter-spacing: 2px;
}

.team-card {
    background: #344E41;
    border-radius: 22px;
    padding: 24px 15px;
    text-align: center;
    min-height: 150px;
}

.team-card p {
    color: #DADBCA;
    font-size: 12px;
    letter-spacing: 2px;
}

.team-card h2 {
    color: #F5F3EC !important;
    font-size: 23px !important;
}

.vs-circle {
    background: #DADBCA;
    color: #344E41;
    width: 55px;
    height: 55px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    margin: 45px auto 0 auto;
}

.stat-card {
    background: #E9E4D4;
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    border: 1px solid #DADBCA;
}

.stat-label {
    color: #588157;
    font-size: 11px;
    letter-spacing: 1px;
    font-weight: 700;
}

.stat-value {
    color: #344E41;
    font-family: 'Playfair Display', serif;
    font-size: 29px;
    font-weight: 700;
}

.result-panel {
    background: #344E41;
    border-radius: 25px;
    padding: 30px;
    margin-top: 25px;
}

.result-panel h2 {
    color: #F5F3EC !important;
}

.result-name {
    color: #E9E4D4;
    font-size: 15px;
    font-weight: 600;
}

.result-pct {
    color: #DADBCA;
    font-family: 'Playfair Display', serif;
    font-size: 40px;
    font-weight: 700;
}

.stButton > button {
    background: #588157;
    color: white;
    border: none;
    height: 55px;
    border-radius: 14px;
    font-weight: 700;
    font-size: 16px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #344E41;
    color: white;
    border: 1px solid #A3B18A;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #FFFEFA;
    border: 1px solid #DADBCA;
    border-radius: 12px;
}

div[data-testid="stMetric"] {
    background: #FFFEFA;
    border: 1px solid #E2E2D5;
    border-radius: 18px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: #588157;
}

div[data-testid="stMetricValue"] {
    color: #344E41;
}

.stProgress > div > div > div > div {
    background: #A3B18A;
}

hr {
    border-color: #DADBCA;
}

.footer {
    text-align: center;
    color: #8A9486;
    font-size: 12px;
    letter-spacing: 2px;
    padding: 30px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOAD MODEL ----------------
with open('pipe.pkl', 'rb') as f:
    pipe = pickle.load(f)


# ---------------- DATA ----------------
teams = [
    'Sunrisers Hyderabad',
    'Mumbai Indians',
    'Royal Challengers Bangalore',
    'Kolkata Knight Riders',
    'Kings XI Punjab',
    'Chennai Super Kings',
    'Rajasthan Royals',
    'Delhi Capitals'
]

cities = [
    'Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
    'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
    'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
    'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
    'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
    'Sharjah', 'Mohali', 'Bengaluru'
]


# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
    <div class="hero-tag">CRICKET • DATA • INTELLIGENCE</div>
    <h1>🏏 IPL Match Predictor</h1>
    <p>Discover the probability. Follow the game. Predict the winner.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- TEAM SELECT ----------------
st.markdown("""
<div class="section-card">
    <div class="section-label">01 — MATCH SETUP</div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox(
        "🏏 Batting team",
        sorted(teams)
    )

with col2:
    bowling_team = st.selectbox(
        "🛡️ Bowling team",
        sorted([t for t in teams if t != batting_team])
    )

selected_city = st.selectbox(
    "📍 Match venue",
    sorted(cities)
)


# ---------------- SCORE INPUT ----------------
st.markdown("""
<div class="section-card">
    <div class="section-label">02 — CURRENT MATCH SITUATION</div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    target = st.number_input(
        "Target runs",
        min_value=1,
        max_value=500,
        value=180
    )

with c2:
    score = st.number_input(
        "Current score",
        min_value=0,
        max_value=500,
        value=100
    )

with c3:
    wickets_out = st.number_input(
        "Wickets lost",
        min_value=0,
        max_value=10,
        value=2
    )

overs = st.number_input(
    "Overs completed",
    min_value=0,
    max_value=19,
    value=10
)


# ---------------- SCOREBOARD PREVIEW ----------------
st.markdown("---")

a, b, c = st.columns([2, 1, 2])

with a:
    st.markdown(f"""
    <div class="team-card">
        <p>BATTING SIDE</p>
        <h2>{batting_team}</h2>
        <p>Current Score: {score}/{wickets_out}</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="vs-circle">VS</div>
    """, unsafe_allow_html=True)

with c:
    st.markdown(f"""
    <div class="team-card">
        <p>BOWLING SIDE</p>
        <h2>{bowling_team}</h2>
        <p>Target: {target}</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- MATCH STATS ----------------
runs_left_preview = max(target - score, 0)
balls_left_preview = max(120 - overs * 6, 0)
wickets_remaining_preview = max(10 - wickets_out, 0)

crr_preview = score / overs if overs > 0 else 0
rrr_preview = (
    runs_left_preview * 6 / balls_left_preview
    if balls_left_preview > 0 else 0
)

st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

stats = [
    ("RUNS LEFT", runs_left_preview),
    ("BALLS LEFT", balls_left_preview),
    ("WICKETS LEFT", wickets_remaining_preview),
    ("REQUIRED RR", f"{rrr_preview:.2f}")
]

for col, (label, value) in zip([c1, c2, c3, c4], stats):
    col.markdown(f"""
    <div class="stat-card">
        <div class="stat-label">{label}</div>
        <div class="stat-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- PREDICTION ----------------
st.markdown("<br>", unsafe_allow_html=True)

if st.button("✨  PREDICT MATCH WINNER", use_container_width=True):

    if score >= target:
        st.success("The batting team has already reached the target!")

    elif overs >= 20:
        st.warning("The innings is over.")

    elif wickets_out >= 10:
        st.warning("All wickets have been lost.")

    else:
        runs_left = target - score
        balls_left = 120 - overs * 6
        wickets_remaining = 10 - wickets_out

        crr = score / overs if overs > 0 else 0
        rrr = runs_left * 6 / balls_left

        input_df = pd.DataFrame({
            'batting_team': [batting_team],
            'bowling_team': [bowling_team],
            'city': [selected_city],
            'runs_left': [runs_left],
            'balls_left': [balls_left],
            'wickets': [wickets_remaining],
            'total_runs_x': [target],
            'crr': [crr],
            'rrr': [rrr]
        })

        result = pipe.predict_proba(input_df)

        loss = float(result[0][0])
        win = float(result[0][1])

        # -------- RESULT CARDS --------
        st.markdown("""
        <div class="result-panel">
            <h2 style="text-align:center;">🏆 Prediction Result</h2>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f"""
            <div class="section-card">
                <div class="result-name">{batting_team}</div>
                <div class="result-pct">{win*100:.1f}%</div>
                <div class="section-label">WIN PROBABILITY</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="section-card">
                <div class="result-name">{bowling_team}</div>
                <div class="result-pct">{loss*100:.1f}%</div>
                <div class="section-label">WIN PROBABILITY</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### Probability comparison")

        st.progress(win)

        col1, col2 = st.columns(2)

        col1.metric("Current Run Rate", f"{crr:.2f}")
        col2.metric("Required Run Rate", f"{rrr:.2f}")

        if win > loss:
            st.success(f"🌿 {batting_team} has the higher predicted winning probability.")
        elif loss > win:
            st.info(f"🌿 {bowling_team} has the higher predicted winning probability.")
        else:
            st.warning("Both teams have equal predicted probability.")


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    MADE WITH ♡ • IPL MACHINE LEARNING PROJECT
</div>
""", unsafe_allow_html=True)
