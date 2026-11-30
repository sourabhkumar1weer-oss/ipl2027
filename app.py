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
        rrr = runs_left * 6 / balls_left if balls_left > 0 else 0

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
