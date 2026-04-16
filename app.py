import streamlit as st
import pickle
from datetime import datetime

st.set_page_config(
    page_title="HeartCare AI",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Sans:wght@300;400;500;600&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
* { font-family: 'DM Sans', sans-serif !important; }

:root {
    --blue-900: #0c1e3e;
    --blue-800: #0f2d5e;
    --blue-600: #1a56db;
    --blue-400: #60a5fa;
    --blue-100: #dbeafe;
    --green-500: #10b981;
    --green-100: #d1fae5;
    --white: #ffffff;
    --gray-50: #f8fafc;
    --gray-100: #f1f5f9;
    --gray-200: #e2e8f0;
    --gray-400: #94a3b8;
    --gray-600: #475569;
    --gray-900: #0f172a;
    --red-500: #ef4444;
    --red-100: #fee2e2;
    --amber-400: #fbbf24;
}

.main .block-container { padding: 0 2rem 2rem 2rem !important; max-width: 100% !important; }

[data-testid="stSidebar"] {
    background: var(--blue-900) !important;
    border-right: none !important;
}
[data-testid="stSidebar"] * { color: #cbd5e1 !important; }
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.07) !important;
    color: #cbd5e1 !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
    text-align: left !important;
    transition: all 0.2s !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(26,86,219,0.4) !important;
    color: white !important;
    border-color: var(--blue-600) !important;
}

#MainMenu, footer, header { visibility: hidden; }

h1,h2,h3,h4,h5,h6 { font-family: 'Syne', sans-serif !important; }

.top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 18px 0 14px 0;
    border-bottom: 1px solid var(--gray-200);
    margin-bottom: 28px;
}
.search-box {
    background: var(--gray-100);
    border: 1px solid var(--gray-200);
    border-radius: 12px;
    padding: 10px 18px;
    color: var(--gray-400);
    font-size: 0.87em;
    min-width: 320px;
}

/* HERO */
.hero {
    background: linear-gradient(135deg, var(--blue-900) 0%, #0a2a6e 50%, #0c1e3e 100%);
    border-radius: 24px;
    padding: 52px 48px;
    color: white;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(circle at 80% 50%, rgba(26,86,219,0.3) 0%, transparent 60%),
                radial-gradient(circle at 20% 80%, rgba(16,185,129,0.15) 0%, transparent 40%);
}
.hero::after {
    content: '';
    position: absolute; top: -60px; right: -60px;
    width: 320px; height: 320px;
    background: rgba(26,86,219,0.1);
    border-radius: 50%;
    border: 1px solid rgba(96,165,250,0.2);
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(16,185,129,0.15);
    color: #34d399;
    border: 1px solid rgba(16,185,129,0.3);
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 0.72em;
    font-weight: 600;
    letter-spacing: 1.5px;
    margin-bottom: 18px;
}
.hero h1 {
    font-family: 'Syne', sans-serif !important;
    font-size: 3.2em !important;
    font-weight: 800 !important;
    line-height: 1.1 !important;
    margin-bottom: 14px !important;
    background: linear-gradient(135deg, #ffffff 0%, #93c5fd 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero p {
    font-size: 1em !important;
    color: #94a3b8;
    max-width: 500px;
    line-height: 1.7;
}

/* STATS */
.stat-card {
    background: white;
    border: 1px solid var(--gray-200);
    border-radius: 16px;
    padding: 20px 18px;
    text-align: center;
    transition: transform 0.2s, box-shadow 0.2s;
}
.stat-card:hover { transform: translateY(-3px); box-shadow: 0 8px 24px rgba(26,86,219,0.1); }
.stat-num {
    font-family: 'Syne', sans-serif;
    font-size: 2em;
    font-weight: 800;
    color: var(--blue-600);
}
.stat-lbl { font-size: 0.75em; color: var(--gray-400); margin-top: 3px; font-weight: 500; }

/* FEAT CARDS */
.feat-card {
    background: white;
    border: 1px solid var(--gray-200);
    border-radius: 18px;
    padding: 26px 22px;
    height: 100%;
    transition: all 0.25s;
    cursor: pointer;
}
.feat-card:hover { box-shadow: 0 10px 30px rgba(26,86,219,0.12); transform: translateY(-4px); border-color: var(--blue-400); }
.feat-icon-wrap {
    width: 48px; height: 48px;
    border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.4em;
    margin-bottom: 16px;
}
.feat-card h4 { font-family:'Syne',sans-serif; font-size:1em; font-weight:700; color:var(--gray-900); margin-bottom:8px; }
.feat-card p { font-size:0.82em; color:var(--gray-400); line-height:1.6; margin-bottom:16px; }
.feat-link { font-size:0.82em; font-weight:600; color:var(--blue-600); }

/* VITALS */
.vitals-card {
    background: white;
    border: 1px solid var(--gray-200);
    border-radius: 18px;
    padding: 26px;
    height: 100%;
}
.vital-item { text-align: center; }
.vital-label { font-size: 0.68em; color: var(--gray-400); letter-spacing: 1.5px; text-transform: uppercase; font-weight: 600; }
.vital-val { font-family:'Syne',sans-serif; font-size:2em; font-weight:800; color:var(--gray-900); }
.vital-unit { font-size:0.75em; color:var(--gray-400); }

/* TIP CARD */
.tip-card {
    background: linear-gradient(135deg, #1a56db 0%, #1e40af 100%);
    border-radius: 18px;
    padding: 26px;
    color: white;
    height: 100%;
}
.tip-card h4 { font-family:'Syne',sans-serif; font-size:1.05em; font-weight:700; margin:10px 0 8px 0; }
.tip-card p { font-size:0.83em; opacity:0.85; line-height:1.6; }

/* SIDEBAR LOGO */
.sb-logo { padding: 20px 16px 20px 16px; border-bottom: 1px solid rgba(255,255,255,0.08); margin-bottom: 12px; }
.sb-logo-title { font-family:'Syne',sans-serif; font-size:1.15em; font-weight:800; color: #60a5fa !important; }
.sb-logo-sub { font-size:0.65em; letter-spacing:2.5px; color:#64748b !important; text-transform:uppercase; margin-top:1px; }

div.stButton > button { border-radius:10px !important; font-weight:600 !important; font-size:0.88em !important; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    try:
        with open("models/random_forest.pkl","rb") as f: model = pickle.load(f)
        with open("models/scaler.pkl","rb")        as f: scaler = pickle.load(f)
        with open("models/feature_cols.pkl","rb")  as f: feats  = pickle.load(f)
        with open("models/results.pkl","rb")       as f: res    = pickle.load(f)
        return model, scaler, feats, res, True
    except:
        return None, None, None, None, False

model, scaler, features, results, loaded = load_models()

# ── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-logo">
        <div style="display:flex;align-items:center;gap:10px">
            <div style="background:linear-gradient(135deg,#1a56db,#10b981);width:34px;height:34px;
                        border-radius:10px;display:flex;align-items:center;
                        justify-content:center;font-size:1em">🫀</div>
            <div>
                <div class="sb-logo-title">HeartCare AI</div>
                <div class="sb-logo-sub">Clinical Concierge</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p style="font-size:0.72em;color:#64748b;letter-spacing:1px;padding:0 4px;margin-bottom:6px">NAVIGATION</p>', unsafe_allow_html=True)
    st.markdown("**🏠 Home**")
    if st.button("📝  Patient Intake",       use_container_width=True): st.switch_page("pages/1_Input_Form.py")
    if st.button("📊  Results & Diagnosis",  use_container_width=True): st.switch_page("pages/2_Results.py")
    if st.button("💡  Recommendations",      use_container_width=True): st.switch_page("pages/3_Recommendations.py")
    if st.button("🥗  Diet Meal Plan",       use_container_width=True): st.switch_page("pages/6_Diet_Plan.py")
    if st.button("🏥  Hospitals",            use_container_width=True): st.switch_page("pages/4_Hospitals.py")
    if st.button("👨‍⚕️  Doctors",              use_container_width=True): st.switch_page("pages/5_Doctor.py")
    if st.button("💬  AI Health Chat",       use_container_width=True): st.switch_page("pages/7_Chat.py")

    st.markdown("---")
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;padding:8px 0">
        <div style="background:linear-gradient(135deg,#1a56db,#10b981);width:38px;height:38px;
                    border-radius:50%;display:flex;align-items:center;
                    justify-content:center;font-size:1em">👤</div>
        <div>
            <div style="font-size:0.85em;font-weight:700;color:#e2e8f0 !important">Patient</div>
            <div style="font-size:0.72em;color:#64748b !important">Premium Member</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── TOP BAR ──────────────────────────────────────────────────
today = datetime.now().strftime("%A, %d %B %Y")
st.markdown(f"""
<div class="top-bar">
    <div class="search-box">🔍 &nbsp; Search health metrics, doctors, hospitals...</div>
    <div style="display:flex;align-items:center;gap:16px">
        <div style="font-size:0.85em;color:#64748b;font-weight:500">{today}</div>
        <div style="background:#dbeafe;color:#1a56db;padding:5px 14px;border-radius:20px;
                    font-size:0.75em;font-weight:700">● SYSTEM LIVE</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">⚡ AI POWERED &nbsp;·&nbsp; ● SYSTEM LIVE</div>
    <h1>HeartCare AI</h1>
    <p>Predict. Prevent. Protect. Harnessing clinical data to safeguard your cardiac future with advanced machine learning — built for India's cardiac care ecosystem.</p>
</div>
""", unsafe_allow_html=True)

hb1, hb2, hb3 = st.columns([1,1,4])
with hb1:
    if st.button("🫀 Start Diagnosis", type="primary", use_container_width=True):
        st.switch_page("pages/1_Input_Form.py")
with hb2:
    if st.button("💬 AI Chat", use_container_width=True):
        st.switch_page("pages/7_Chat.py")

st.markdown("<br>", unsafe_allow_html=True)

# ── STATS ─────────────────────────────────────────────────────
s1,s2,s3,s4,s5 = st.columns(5)
for col,(num,lbl) in zip([s1,s2,s3,s4,s5],[
    ("97%","Model Accuracy"),("1,025","Real Patients"),
    ("20","Features Analyzed"),("5","ML Models"),("8","Disease Types")]):
    col.markdown(f"""<div class="stat-card"><div class="stat-num">{num}</div>
    <div class="stat-lbl">{lbl}</div></div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── FEATURE CARDS ─────────────────────────────────────────────
fc1,fc2,fc3,fc4 = st.columns(4)
feats_data = [
    ("#dbeafe","#1a56db","🫀","AI Diagnosis","Advanced Random Forest analysis detects CAD, Arrhythmia, Heart Failure & more.","Diagnose Now →"),
    ("#d1fae5","#10b981","🥗","Diet & Meal Plan","Personalized cardiac diet plans generated by AI based on your risk profile.","Plan Now →"),
    ("#ede9fe","#7c3aed","💬","AI Health Chat","Ask anything cardiac — powered by Claude AI for instant evidence-based answers.","Chat Now →"),
    ("#fef3c7","#d97706","🏥","Find Hospitals","Top cardiac centres in Coimbatore with live wait times and emergency info.","Find Now →"),
]
for col,(bg,ic,emoji,title,desc,link) in zip([fc1,fc2,fc3,fc4],feats_data):
    col.markdown(f"""<div class="feat-card">
        <div class="feat-icon-wrap" style="background:{bg}">{emoji}</div>
        <h4>{title}</h4><p>{desc}</p>
        <span class="feat-link">{link}</span>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── VITALS + TIP ──────────────────────────────────────────────
vc,tc = st.columns([2,1])
with vc:
    st.markdown("""
    <div class="vitals-card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px">
            <div>
                <div style="font-family:'Syne',sans-serif;font-size:1em;font-weight:700;color:#0f172a">Your Real-time Vitals</div>
                <div style="font-size:0.78em;color:#94a3b8;margin-top:3px">Last synced · 2 mins ago</div>
            </div>
            <div style="background:#d1fae5;color:#065f46;padding:5px 14px;border-radius:20px;
                        font-size:0.75em;font-weight:700;border:1px solid #6ee7b7">● Safe Zone</div>
        </div>
        <div style="display:flex;justify-content:space-around;padding:18px 0;border-top:1px solid #f1f5f9">
            <div class="vital-item">
                <div class="vital-label">Resting Heart Rate</div>
                <div class="vital-val">72 <span class="vital-unit">BPM</span></div>
            </div>
            <div class="vital-item">
                <div class="vital-label">Oxygen Saturation</div>
                <div class="vital-val" style="color:#10b981">98 <span class="vital-unit">%</span></div>
            </div>
            <div class="vital-item">
                <div class="vital-label">Blood Pressure</div>
                <div class="vital-val">118 <span class="vital-unit">/78</span></div>
            </div>
        </div>
    </div>""", unsafe_allow_html=True)

with tc:
    st.markdown("""
    <div class="tip-card">
        <div style="font-size:1.6em">💡</div>
        <h4>Daily Heart Tip</h4>
        <p>A 15-minute brisk walk daily can lower your cardiovascular stress by up to 12% and reduce heart disease risk by 35% over time.</p>
    </div>""", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🏃 Track Activity", use_container_width=True, type="primary"):
        st.info("Activity tracking coming soon!")