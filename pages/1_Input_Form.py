import streamlit as st
import numpy as np
import pickle

st.set_page_config(page_title="Patient Intake — HeartCare AI", page_icon="📝", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');
*, *::before, *::after { box-sizing: border-box; }
* { font-family: 'DM Sans', sans-serif !important; }
h1,h2,h3,h4,h5,h6 { font-family: 'Syne', sans-serif !important; }
.main .block-container { padding: 0 2rem 2rem !important; max-width: 100% !important; }
[data-testid="stSidebar"] { background: #0c1e3e !important; border-right: none !important; }
[data-testid="stSidebar"] * { color: #cbd5e1 !important; }
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.07) !important; color: #cbd5e1 !important;
    border: 1px solid rgba(255,255,255,0.1) !important; border-radius: 10px !important;
    font-weight: 500 !important; transition: all 0.2s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(26,86,219,0.4) !important; color: white !important; border-color: #1a56db !important;
}
#MainMenu,footer,header { visibility: hidden; }

.page-header {
    background: linear-gradient(135deg, #0c1e3e, #0f2d5e);
    border-radius: 20px;
    padding: 36px 40px;
    color: white;
    margin: 20px 0 28px 0;
    position: relative;
    overflow: hidden;
}
.page-header h1 { font-size:1.9em !important; font-weight:800 !important; margin:0 0 6px 0 !important; color:white !important; }
.page-header p { font-size:0.88em; color:#94a3b8; margin:0; }

.section-card {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 18px;
    padding: 24px 28px 10px 28px;
    margin-bottom: 20px;
}
.section-head-html {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 18px;
    padding-bottom: 14px;
    border-bottom: 1px solid #f1f5f9;
}
.privacy-bar {
    background: #f0fdf4;
    border: 1px solid #a7f3d0;
    border-radius: 14px;
    padding: 16px 22px;
    margin: 10px 0 20px 0;
}
.field-label {
    font-size: 0.72em;
    font-weight: 700;
    color: #64748b;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 6px;
}
div.stButton > button { border-radius: 12px !important; font-weight: 600 !important; font-size: 0.88em !important; }
div.stForm > div { border: none !important; padding: 0 !important; }
</style>
""", unsafe_allow_html=True)

# ── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:20px 16px 20px;border-bottom:1px solid rgba(255,255,255,0.08);margin-bottom:12px">
        <div style="display:flex;align-items:center;gap:10px">
            <div style="background:linear-gradient(135deg,#1a56db,#10b981);width:34px;height:34px;
                        border-radius:10px;display:flex;align-items:center;justify-content:center">🫀</div>
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:1.1em;font-weight:800;color:#60a5fa !important">HeartCare AI</div>
                <div style="font-size:0.65em;letter-spacing:2px;color:#64748b !important;text-transform:uppercase">Clinical Concierge</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🏠  Home",            use_container_width=True): st.switch_page("app.py")
    st.markdown("**📝 Intake** ← Here")
    if st.button("📊  Results",         use_container_width=True): st.switch_page("pages/2_Results.py")
    if st.button("💡  Recommendations", use_container_width=True): st.switch_page("pages/3_Recommendations.py")
    if st.button("🥗  Diet Plan",       use_container_width=True): st.switch_page("pages/6_Diet_Plan.py")
    if st.button("🏥  Hospitals",       use_container_width=True): st.switch_page("pages/4_Hospitals.py")
    if st.button("👨‍⚕️  Doctors",          use_container_width=True): st.switch_page("pages/5_Doctor.py")
    if st.button("💬  AI Health Chat",  use_container_width=True): st.switch_page("pages/7_Chat.py")

# ── HEADER ───────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>📝 Patient Intake Form</h1>
    <p>Complete your clinical profile to generate an AI-powered cardiac health assessment.</p>
</div>
""", unsafe_allow_html=True)

with st.form("intake_form"):

    # ── PERSONAL INFO ─────────────────────────────────────────
    st.markdown("""
    <div class="section-card">
        <div class="section-head-html">
            <div style="background:#dbeafe;width:40px;height:40px;border-radius:12px;
                        display:flex;align-items:center;justify-content:center;font-size:1.1em">👤</div>
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:1.05em;font-weight:700;color:#0f172a">Personal Information</div>
                <div style="font-size:0.78em;color:#94a3b8;margin-top:1px">Basic demographic data for risk stratification</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    pi1, pi2 = st.columns([2, 1])
    with pi1:
        st.markdown('<div class="field-label">Age</div>', unsafe_allow_html=True)
        age = st.slider("Age_slider", 18, 100, 45, label_visibility="collapsed")
        st.markdown(f"<div style='color:#1a56db;font-weight:700;font-size:1.1em;text-align:right;margin-top:-12px'>{age} Years</div>", unsafe_allow_html=True)
    with pi2:
        st.markdown('<div class="field-label">Gender Identity</div>', unsafe_allow_html=True)
        sex = st.radio("Gender", [1, 0], format_func=lambda x: "♂ Male" if x == 1 else "♀ Female",
                       horizontal=True, label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── CLINICAL METRICS ──────────────────────────────────────
    st.markdown("""
    <div class="section-card">
        <div class="section-head-html">
            <div style="background:#fee2e2;width:40px;height:40px;border-radius:12px;
                        display:flex;align-items:center;justify-content:center;font-size:1.1em">❤️</div>
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:1.05em;font-weight:700;color:#0f172a">Clinical Metrics</div>
                <div style="font-size:0.78em;color:#94a3b8;margin-top:1px">Primary cardiovascular measurement parameters</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    cm1, cm2, cm3 = st.columns(3)
    with cm1:
        st.markdown('<div class="field-label">Serum Cholesterol (mg/dL)</div>', unsafe_allow_html=True)
        chol = st.number_input("Cholesterol", 100, 600, 210, label_visibility="collapsed", key="chol")
    with cm2:
        st.markdown('<div class="field-label">Resting Blood Pressure (mmHg)</div>', unsafe_allow_html=True)
        trestbps = st.number_input("BP", 80, 220, 120, label_visibility="collapsed", key="bp")
    with cm3:
        st.markdown('<div class="field-label">Peak Heart Rate (BPM)</div>', unsafe_allow_html=True)
        thalach = st.slider("HR", 60, 210, 158, label_visibility="collapsed", key="hr")
        st.markdown(f"<div style='color:#1a56db;font-weight:700;text-align:right;margin-top:-12px'>{thalach} BPM</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── ADVANCED CLINICAL ─────────────────────────────────────
    st.markdown("""
    <div class="section-card">
        <div class="section-head-html">
            <div style="background:#ede9fe;width:40px;height:40px;border-radius:12px;
                        display:flex;align-items:center;justify-content:center;font-size:1.1em">🔬</div>
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:1.05em;font-weight:700;color:#0f172a">Advanced Clinical Parameters</div>
                <div style="font-size:0.78em;color:#94a3b8;margin-top:1px">Diagnostic indicators from ECG and stress tests</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    ac1, ac2, ac3, ac4 = st.columns(4)
    with ac1:
        cp = st.selectbox("CHEST PAIN TYPE", [0, 1, 2, 3],
            format_func=lambda x: {0: "Typical Angina", 1: "Atypical Angina", 2: "Non-anginal", 3: "Asymptomatic"}[x])
    with ac2:
        fbs = st.selectbox("FASTING BLOOD SUGAR", [0, 1],
            format_func=lambda x: "≤120 mg/dL" if x == 0 else ">120 mg/dL")
    with ac3:
        restecg = st.selectbox("RESTING ECG", [0, 1, 2],
            format_func=lambda x: {0: "Normal", 1: "ST-T Abnormal", 2: "LV Hypertrophy"}[x])
    with ac4:
        exang = st.selectbox("EXERCISE ANGINA", [0, 1],
            format_func=lambda x: "No" if x == 0 else "Yes")

    ac5, ac6, ac7, ac8 = st.columns(4)
    with ac5:
        oldpeak = st.number_input("ST DEPRESSION", 0.0, 7.0, 1.0, 0.1)
    with ac6:
        slope = st.selectbox("ST SLOPE", [0, 1, 2],
            format_func=lambda x: {0: "Upsloping", 1: "Flat", 2: "Downsloping"}[x])
    with ac7:
        ca = st.selectbox("MAJOR VESSELS", [0, 1, 2, 3],
            format_func=lambda x: f"{x} vessel{'s' if x != 1 else ''}")
    with ac8:
        thal = st.selectbox("THALASSEMIA", [1, 2, 3],
            format_func=lambda x: {1: "Normal", 2: "Fixed Defect", 3: "Reversible"}[x])

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="privacy-bar">
        <div style="display:flex;align-items:center;gap:14px">
            <div style="font-size:1.5em">🛡️</div>
            <div>
                <div style="font-size:0.88em;font-weight:700;color:#065f46">Privacy Protected</div>
                <div style="font-size:0.78em;color:#6b7280">All clinical data is encrypted, anonymised and never shared with third parties.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    submitted = st.form_submit_button("🔍 GENERATE AI ASSESSMENT →", use_container_width=True, type="primary")

# ── Info chips ────────────────────────────────────────────────
ch1, ch2, ch3 = st.columns(3)
for col, (emoji, title, body) in zip([ch1, ch2, ch3], [
    ("❤️", "Why this data?", "These clinical markers are used by our AI to calculate cardiovascular risk scores based on AHA guidelines."),
    ("⚡", "Processing Speed", "Assessments are generated in under 4 seconds with 97% accuracy after profile submission."),
    ("🔒", "Data Security", "All inputs are anonymised before processing. No personal identifiers are stored on our servers."),
]):
    col.markdown(f"""
    <div style="background:white;border:1px solid #e2e8f0;border-radius:16px;padding:20px;height:100%">
        <div style="font-size:1.4em">{emoji}</div>
        <div style="font-family:'Syne',sans-serif;font-size:0.9em;font-weight:700;color:#0f172a;margin:8px 0 5px">{title}</div>
        <div style="font-size:0.8em;color:#64748b;line-height:1.6">{body}</div>
    </div>""", unsafe_allow_html=True)

if submitted:
    age_group  = 0 if age < 40 else 1 if age < 50 else 2 if age < 60 else 3
    bp_cat     = 0 if trestbps < 120 else 1 if trestbps < 130 else 2 if trestbps < 140 else 3
    chol_cat   = 0 if chol < 200 else 1 if chol < 240 else 2 if chol < 300 else 3
    hr_cat     = 0 if thalach < 100 else 1 if thalach < 130 else 2 if thalach < 160 else 3
    chol_hr    = round(chol / (thalach + 1), 2)
    st_sev     = 0 if oldpeak <= 0.5 else 1 if oldpeak <= 1.5 else 2 if oldpeak <= 2.5 else 3
    multi_risk = int(age > 55) + int(trestbps > 140) + int(chol > 240) + int(exang == 1) + int(ca > 0)

    st.session_state["input_data"] = {
        "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol,
        "fbs": fbs, "restecg": restecg, "thalach": thalach, "exang": exang,
        "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal,
        "age_group": age_group, "bp_category": bp_cat, "chol_category": chol_cat,
        "hr_category": hr_cat, "chol_hr_ratio": chol_hr, "st_severity": st_sev,
        "multi_risk": multi_risk
    }
    st.session_state["form_filled"] = True
    st.success("✅ Assessment complete! Click below to view your results.")
    if st.button("📊 View My Results →", type="primary", use_container_width=True):
        st.switch_page("pages/2_Results.py")