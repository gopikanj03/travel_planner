import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CSS ----------------
st.markdown("""
<style>

/* Font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #d7e8ff, #d9d4ff);
}

/* Remove Streamlit default UI */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main width */
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar Card */
.side-panel {
    background: rgba(255,255,255,0.78);
    backdrop-filter: blur(12px);
    border-radius: 28px;
    padding: 30px;
    min-height: 760px;
    box-shadow: 0 15px 30px rgba(0,0,0,0.06);
}

/* Brand */
.brand {
    font-size: 30px;
    font-weight: 800;
    color: #111827;
    line-height: 1.3;
    margin-bottom: 35px;
}

/* Sidebar menu */
.menu {
    padding: 12px 18px;
    border-radius: 14px;
    margin-bottom: 12px;
    font-weight: 600;
    color: #374151;
}

.menu.active {
    background: #111827;
    color: white;
}

/* Main Shell */
.dashboard-shell {
    background: rgba(255,255,255,0.72);
    backdrop-filter: blur(12px);
    border-radius: 28px;
    padding: 30px;
    box-shadow: 0 18px 40px rgba(0,0,0,0.06);
}

/* Heading */
.hero {
    font-size: 52px;
    font-weight: 800;
    color: #111827;
    margin-bottom: 8px;
}

.subhero {
    color: #6b7280;
    font-size: 18px;
    margin-bottom: 25px;
}

/* Cards */
.card {
    border-radius: 22px;
    padding: 22px;
    min-height: 160px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.04);
}

.yellow {background:#fff1c9;}
.blue {background:#dcecff;}
.purple {background:#ece7ff;}

.card-title {
    font-size: 15px;
    color:#6b7280;
    margin-bottom:22px;
}

.card-value {
    font-size: 38px;
    font-weight: 800;
    color:#111827;
}

/* Input */
.stTextInput > div > div > input {
    height: 58px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    font-size: 16px;
    padding-left: 16px;
}

/* Button */
.stButton > button {
    width: 100%;
    height: 58px;
    border: none;
    border-radius: 18px;
    background: linear-gradient(90deg,#111827,#1f2937);
    color: white;
    font-size: 18px;
    font-weight: 700;
}

/* Result */
.result-box {
    background: white;
    border-radius: 24px;
    padding: 28px;
    margin-top: 22px;
    box-shadow: 0 12px 28px rgba(0,0,0,0.05);
}

/* Text */
.small-muted {
    color:#6b7280;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LAYOUT ----------------
left, right = st.columns([1, 4])

# ---------------- LEFT PANEL ----------------
with left:

    st.markdown("## Smart Travel Planner")

    st.write("")

    st.button("Dashboard", use_container_width=True)
    st.button("Trips", use_container_width=True)
    st.button("Weather", use_container_width=True)
    st.button("Routes", use_container_width=True)
    st.button("Saved Plans", use_container_width=True)

    st.write("")
    st.write("")
    st.markdown("### Example Queries")

    st.markdown("""
- Can I travel to Munnar tomorrow?
- Plan one-day trip to Fort Kochi
- Suggest places in Vagamon
- Tourist attractions in Alappuzha
""")

    st.write("")
    st.caption("Powered by FastAPI + LangGraph + Gemma")

# ---------------- RIGHT PANEL ----------------
with right:

    st.markdown('<div class="dashboard-shell">', unsafe_allow_html=True)

    # Heading
    st.markdown('<div class="hero">Smart Travel Planner</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subhero">AI-powered assistant for trips, weather, routes and destinations</div>',
        unsafe_allow_html=True
    )

    # Stats Cards
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card yellow">
            <div class="card-title">Trips Planned</div>
            <div class="card-value">124</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card blue">
            <div class="card-title">Cities Covered</div>
            <div class="card-value">37</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card purple">
            <div class="card-title">AI Accuracy</div>
            <div class="card-value">96%</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Input
    query = st.text_input(
        "Travel Query",
        placeholder="Ask something like: Plan a one-day trip to Fort Kochi",
        label_visibility="collapsed"
    )

    # Button
    if st.button("🚀 Generate Travel Plan"):

        if query.strip() == "":
            st.warning("Please enter a travel query.")

        else:
            with st.spinner("Planning your trip..."):

                try:
                    response = requests.post(
                        "http://127.0.0.1:8000/query",
                        json={"query": query}
                    )

                    data = response.json()

                    if data["success"]:
                        st.markdown(f"""
                        <div class="result-box">
                            <h2>✈️ Travel Result</h2>
                            <p style="font-size:17px; line-height:1.8;">
                            {data["answer"]}
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error("Something went wrong.")

                except:
                    st.error("Backend not running. Start FastAPI server.")

    st.markdown('</div>', unsafe_allow_html=True)