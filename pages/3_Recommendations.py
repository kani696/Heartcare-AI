import streamlit as st
import requests, json

st.set_page_config(page_title="Recommendations — HeartCare AI", page_icon="💡", layout="wide")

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
    border: 1px solid rgba(255,255,255,0.1) !important; border-radius: 10px !important; font-weight: 500 !important;
}
[data-testid="stSidebar"] .stButton > button:hover { background: rgba(26,86,219,0.4) !important; color: white !important; }
#MainMenu,footer,header { visibility: hidden; }

.page-header {
    background: linear-gradient(135deg, #0c1e3e, #0f2d5e);
    border-radius: 20px; padding: 32px 40px;
    color: white; margin: 20px 0 24px; position: relative; overflow: hidden;
}
.page-header h1 { font-size:1.9em !important; font-weight:800 !important; margin:0 0 5px 0 !important; }
.page-header p { font-size:0.88em; color:#94a3b8; margin:0; }

.rec-section {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 18px;
    padding: 26px;
    margin-bottom: 20px;
}
.section-head {
    display:flex; align-items:center; gap:12px;
    margin-bottom:20px; padding-bottom:14px;
    border-bottom:1px solid #f1f5f9;
}
.section-icon { width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:1.1em; }
.section-title { font-family:'Syne',sans-serif;font-size:1.05em;font-weight:700;color:#0f172a; }

.rec-item {
    background:#f8fafc;border-radius:12px;
    padding:14px 18px;margin-bottom:10px;
    border-left:4px solid;
    display:flex;align-items:flex-start;gap:12px;
}
.med-row {
    background:#f8fafc;border-radius:12px;padding:14px 18px;
    margin-bottom:10px;display:flex;justify-content:space-between;align-items:center;
}
.pill { padding:4px 14px;border-radius:20px;font-size:0.72em;font-weight:700; }

.side-card {
    background:white;border:1px solid #e2e8f0;
    border-radius:16px;padding:20px;margin-bottom:14px;
}
.metric-pill {
    background:#f1f5f9;border-radius:10px;
    padding:14px;text-align:center;
}
.pill-label { font-size:0.65em;color:#94a3b8;font-weight:700;letter-spacing:1px;text-transform:uppercase; }
.pill-value { font-family:'Syne',sans-serif;font-size:1.15em;font-weight:800;color:#0f172a;margin-top:2px; }

div.stButton > button { border-radius:12px !important; font-weight:600 !important; }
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
    if st.button("📝  Intake",          use_container_width=True): st.switch_page("pages/1_Input_Form.py")
    if st.button("📊  Results",         use_container_width=True): st.switch_page("pages/2_Results.py")
    st.markdown("**💡 Recommendations** ← Here")
    if st.button("🥗  Diet Plan",       use_container_width=True): st.switch_page("pages/6_Diet_Plan.py")
    if st.button("🏥  Hospitals",       use_container_width=True): st.switch_page("pages/4_Hospitals.py")
    if st.button("👨‍⚕️  Doctors",          use_container_width=True): st.switch_page("pages/5_Doctor.py")
    if st.button("💬  AI Health Chat",  use_container_width=True): st.switch_page("pages/7_Chat.py")

risk   = st.session_state.get("risk_level","MEDIUM")
d_prob = st.session_state.get("disease_prob", 0.5)
data   = st.session_state.get("input_data", {})
rc     = {"LOW":"#10b981","MEDIUM":"#f59e0b","HIGH":"#ef4444"}.get(risk,"#f59e0b")

# ── Build recs based on risk ──────────────────────────────────
if risk=="HIGH":
    sodium_cap="1,200 mg"; fiber_goal="40g"; caffeine="None (avoid completely)"
    sleep_hack="Avoid screens 2 hrs before bed; try 4-7-8 breathing"
    zone_target="60 min/day"; walk_type="Supervised cardiac walk"
    physical = [
        ("🚶","Supervised Cardiac Walk","30 min gentle walk with HR monitoring — keep HR < 100 BPM","#ef4444"),
        ("🧘","Pranayama Breathing","20 min pranayama/deep breathing to lower cortisol and BP","#1a56db"),
        ("🤸","Light Stretching","15 min morning stretching to improve circulation — avoid heavy lifting","#10b981"),
        ("❌","Avoid High-Intensity Exercise","No running, HIIT, or heavy weights until cardiologist clearance","#ef4444"),
    ]
    mental = [
        ("🧠","Stress Management","Practice mindfulness meditation 20 min/day — stress directly worsens CAD","#1a56db"),
        ("😴","Sleep Hygiene","Target 7-8 hrs sleep; poor sleep increases cardiac event risk by 48%","#7c3aed"),
        ("👥","Social Support","Maintain strong social connections — loneliness increases heart disease risk by 29%","#10b981"),
        ("🚫","Avoid Alcohol","Alcohol raises BP and triggers arrhythmia — complete cessation recommended","#ef4444"),
        ("🚭","Quit Smoking","If applicable — smoking doubles CAD progression risk","#ef4444"),
    ]
    food = [
        ("🐟","Omega-3 Rich Foods","Salmon, mackerel, sardines, flaxseeds — 3x per week to reduce inflammation","#10b981"),
        ("🥦","Cruciferous Vegetables","Broccoli, spinach, kale daily — rich in CoQ10 and cardiac antioxidants","#10b981"),
        ("🧄","Garlic & Turmeric","Natural BP reducers — add to daily cooking, avoid supplements without doctor advice","#1a56db"),
        ("🚫","Avoid Processed Foods","No namkeen, chips, packaged food — high sodium raises BP dangerously","#ef4444"),
        ("🚫","Avoid Saturated Fats","No red meat, full-fat dairy, vanaspati — clogs coronary arteries","#ef4444"),
        ("🫐","Antioxidant Fruits","Blueberries, pomegranate, amla — proven to reduce oxidative cardiac stress","#10b981"),
    ]
    meds = [
        ("Aspirin 75mg","Daily antiplatelet therapy","Consult Doctor","#fef2f2","#ef4444"),
        ("Atorvastatin","Cholesterol management","Consult Doctor","#fef2f2","#ef4444"),
        ("Beta-Blockers","Heart rate control","Consult Doctor","#fef2f2","#ef4444"),
        ("Omega-3 1000mg","Anti-inflammatory supplement","OTC Available","#f0fdf4","#10b981"),
        ("CoQ10 200mg","Cardiac energy support","OTC Available","#f0fdf4","#10b981"),
    ]
elif risk=="MEDIUM":
    sodium_cap="1,500 mg"; fiber_goal="35g"; caffeine="Cut off by 2:00 PM"
    sleep_hack="Lower room temp to 19°C; limit caffeine after 2 PM"
    zone_target="45 min/day"; walk_type="Brisk morning walk"
    physical = [
        ("🚶","Brisk Morning Walk","45 min at moderate pace (60-70% max HR) — 5 days a week","#1a56db"),
        ("🧘","Yoga & Pranayama","30 min yoga 3x/week — proven to reduce cardiac risk by 20%","#7c3aed"),
        ("🏊","Swimming","Low-impact cardio — 2x/week if accessible, excellent for heart health","#10b981"),
        ("💪","Light Resistance Training","2x/week — improves metabolic health and reduces insulin resistance","#f59e0b"),
    ]
    mental = [
        ("🧠","Mindfulness Meditation","10-15 min daily meditation — reduces systolic BP by 4-6 mmHg","#1a56db"),
        ("😴","Sleep Schedule","Maintain consistent 10:30 PM sleep — irregular sleep raises cardiac risk","#7c3aed"),
        ("🚫","Limit Alcohol","Max 1 unit/week — alcohol raises triglycerides and blood pressure","#f59e0b"),
        ("🤝","Work-Life Balance","High chronic stress raises cortisol, worsening cardiac markers","#10b981"),
    ]
    food = [
        ("🐟","Omega-3 Sources","Salmon, walnuts, flaxseeds 3-4x/week for anti-inflammatory benefit","#10b981"),
        ("🥬","DASH Diet Pattern","More vegetables, fruits, whole grains, less sodium and red meat","#10b981"),
        ("🫘","Legumes Daily","Dal, rajma, chickpeas — lower LDL cholesterol naturally","#1a56db"),
        ("🚫","Reduce Salt Intake","Cook without added salt; use herbs, lime, turmeric instead","#f59e0b"),
        ("🥑","Healthy Fats","Olive oil, avocado, nuts — replace saturated fats in cooking","#10b981"),
    ]
    meds = [
        ("Omega-3 1000mg","Reduce inflammation","OTC Available","#f0fdf4","#10b981"),
        ("Magnesium 400mg","Heart rhythm support","OTC Available","#f0fdf4","#10b981"),
        ("Vitamin D3 2000IU","Cardiovascular health","OTC Available","#f0fdf4","#10b981"),
        ("CoQ10 100mg","Cellular energy & heart function","OTC Available","#f0fdf4","#10b981"),
    ]
else:
    sodium_cap="2,000 mg"; fiber_goal="30g"; caffeine="Cut off by 4:00 PM"
    sleep_hack="Maintain consistent 10:30 PM sleep schedule for optimal HRV"
    zone_target="30 min/day"; walk_type="Morning jog or brisk walk"
    physical = [
        ("🏃","Regular Aerobic Exercise","30 min/day, 5 days/week — jogging, cycling or swimming","#10b981"),
        ("💪","Strength Training","2x/week full body workout — maintains cardiac metabolic health","#1a56db"),
        ("🧘","Yoga","1-2x/week yoga for flexibility and stress management","#7c3aed"),
    ]
    mental = [
        ("😴","Quality Sleep","7-9 hours per night — maintain consistent sleep schedule","#1a56db"),
        ("🧠","Stress Management","Regular relaxation practices — maintain healthy cortisol levels","#7c3aed"),
        ("🚫","Avoid Smoking","If smoker, quit now — most impactful lifestyle change for heart health","#ef4444"),
    ]
    food = [
        ("🥗","Balanced Diet","Plenty of fruits, vegetables, whole grains, lean protein daily","#10b981"),
        ("🐟","Omega-3 Weekly","Fatty fish 2x/week for heart health maintenance","#10b981"),
        ("💧","Hydration","2.5-3 litres water daily — maintain optimal blood viscosity","#1a56db"),
        ("🚫","Limit Processed Foods","Reduce packaged snacks, fried food and sugary beverages","#f59e0b"),
    ]
    meds = [
        ("Multivitamin","General health maintenance","OTC Available","#f0fdf4","#10b981"),
        ("Vitamin D3 1000IU","Bone & cardiovascular support","OTC Available","#f0fdf4","#10b981"),
        ("Omega-3 500mg","Heart health maintenance","OTC Available","#f0fdf4","#10b981"),
    ]

# ── PAGE HEADER ───────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>💡 Personalised Recommendations</h1>
    <p>AI-optimised protocols tailored to your cardiovascular risk — physical, mental, nutritional & behavioural.</p>
</div>
""", unsafe_allow_html=True)

main_col, side_col = st.columns([2,1])

with main_col:
    # ── PHYSICAL ─────────────────────────────────────────────
    st.markdown("""
    <div class="rec-section">
        <div class="section-head">
            <div class="section-icon" style="background:#dbeafe">🏃</div>
            <div><div class="section-title">Physical Activity Protocol</div></div>
        </div>
    </div>""", unsafe_allow_html=True)
    for emoji,title,body,color in physical:
        st.markdown(f"""
        <div class="rec-item" style="border-left-color:{color}">
            <div style="font-size:1.4em">{emoji}</div>
            <div>
                <div style="font-size:0.9em;font-weight:700;color:#0f172a;margin-bottom:3px">{title}</div>
                <div style="font-size:0.82em;color:#64748b;line-height:1.5">{body}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    # Zone 2 target pill
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#dbeafe,#ede9fe);border-radius:12px;padding:14px 18px;
                margin-top:10px;display:flex;justify-content:space-between;align-items:center">
        <div style="font-size:0.88em;font-weight:600;color:#1e40af">🎯 Zone 2 Cardio Target</div>
        <div style="font-family:'Syne',sans-serif;font-size:1.1em;font-weight:800;color:#1a56db">{zone_target}</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── MENTAL HEALTH ─────────────────────────────────────────
    st.markdown("""
    <div class="rec-section">
        <div class="section-head">
            <div class="section-icon" style="background:#ede9fe">🧠</div>
            <div><div class="section-title">Mental Health & Behavioural Guidance</div></div>
        </div>
    </div>""", unsafe_allow_html=True)
    for emoji,title,body,color in mental:
        st.markdown(f"""
        <div class="rec-item" style="border-left-color:{color}">
            <div style="font-size:1.4em">{emoji}</div>
            <div>
                <div style="font-size:0.9em;font-weight:700;color:#0f172a;margin-bottom:3px">{title}</div>
                <div style="font-size:0.82em;color:#64748b;line-height:1.5">{body}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── NUTRITION ─────────────────────────────────────────────
    st.markdown("""
    <div class="rec-section">
        <div class="section-head">
            <div class="section-icon" style="background:#d1fae5">🥗</div>
            <div><div class="section-title">Cardiac Nutrition Guidelines</div></div>
        </div>
    </div>""", unsafe_allow_html=True)

    p1,p2,p3 = st.columns(3)
    for col,(lbl,val) in zip([p1,p2,p3],[
        ("Sodium Cap",sodium_cap),("Daily Fibre",fiber_goal),("Caffeine Cut-off",caffeine)]):
        col.markdown(f"""<div class="metric-pill">
            <div class="pill-label">{lbl}</div>
            <div class="pill-value">{val}</div>
        </div>""", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    for emoji,title,body,color in food:
        st.markdown(f"""
        <div class="rec-item" style="border-left-color:{color}">
            <div style="font-size:1.4em">{emoji}</div>
            <div>
                <div style="font-size:0.9em;font-weight:700;color:#0f172a;margin-bottom:3px">{title}</div>
                <div style="font-size:0.82em;color:#64748b;line-height:1.5">{body}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── MEDICINES ─────────────────────────────────────────────
    st.markdown("""
    <div class="rec-section">
        <div class="section-head">
            <div class="section-icon" style="background:#fee2e2">💊</div>
            <div><div class="section-title">Medicine & Supplement Suggestions</div></div>
        </div>
    </div>""", unsafe_allow_html=True)
    for med,desc,avail,bg,color in meds:
        st.markdown(f"""
        <div class="med-row" style="background:{bg}">
            <div>
                <div style="font-size:0.9em;font-weight:700;color:#0f172a">💊 {med}</div>
                <div style="font-size:0.78em;color:#94a3b8;margin-top:2px">{desc}</div>
            </div>
            <span style="background:white;color:{color};padding:4px 14px;
                         border-radius:20px;font-size:0.75em;font-weight:700;border:1px solid {color}">{avail}</span>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#fef2f2;border:1px solid #fca5a5;border-radius:12px;
                padding:12px 16px;margin-top:10px">
        <span style="font-size:0.8em;color:#dc2626">
            ⚠️ <b>Disclaimer:</b> Always consult a qualified cardiologist before starting any medication or supplement.
        </span>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    n1,n2 = st.columns(2)
    with n1:
        if st.button("🥗 View Full Diet Plan →", use_container_width=True, type="primary"):
            st.switch_page("pages/6_Diet_Plan.py")
    with n2:
        if st.button("🏥 Find Hospitals →", use_container_width=True):
            st.switch_page("pages/4_Hospitals.py")

with side_col:
    # Sleep Card
    st.markdown(f"""
    <div class="side-card">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:14px">
            <div style="background:#fef3c7;width:32px;height:32px;border-radius:8px;
                        display:flex;align-items:center;justify-content:center">🌙</div>
            <div style="font-family:'Syne',sans-serif;font-size:0.95em;font-weight:700;color:#0f172a">Circadian Rhythm</div>
        </div>
        <div style="font-size:0.68em;color:#94a3b8;font-weight:600;margin-bottom:4px">SLEEP TARGET</div>
        <div style="font-size:0.88em;font-weight:600;color:#0f172a;margin-bottom:12px">7-8 hours per night</div>
        <div style="height:6px;background:#f1f5f9;border-radius:3px;margin-bottom:14px">
            <div style="width:57%;height:100%;background:{rc};border-radius:3px"></div>
        </div>
        <div style="font-size:0.68em;color:#94a3b8;font-weight:600;margin-bottom:4px">DEEP SLEEP HACK</div>
        <div style="font-size:0.82em;font-weight:600;color:#0f172a">{sleep_hack}</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Sync Sleep Tracker", use_container_width=True, type="primary"):
        st.success("Synced!")

    st.markdown("<br>", unsafe_allow_html=True)

    # Risk Summary
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,{rc}18,{rc}08);
                border:1.5px solid {rc}44;border-radius:16px;padding:20px">
        <div style="font-size:0.68em;font-weight:700;color:#94a3b8;letter-spacing:1.5px;margin-bottom:8px">YOUR RISK LEVEL</div>
        <div style="font-family:'Syne',sans-serif;font-size:2.2em;font-weight:900;color:{rc}">{risk}</div>
        <div style="font-size:0.82em;color:#475569;margin-top:6px">{d_prob*100:.1f}% disease probability</div>
        <div style="margin-top:14px;height:6px;background:{rc}22;border-radius:3px">
            <div style="width:{d_prob*100:.0f}%;height:100%;background:{rc};border-radius:3px"></div>
        </div>
        <div style="margin-top:12px;font-size:0.78em;color:#475569;line-height:1.5">
            {'⚠️ Immediate cardiologist consultation strongly recommended.' if risk=='HIGH'
             else '📋 Routine consultation advised within 2-4 weeks.' if risk=='MEDIUM'
             else '✅ Annual cardiac checkup is sufficient.'}
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Behavioural Do/Don't
    st.markdown(f"""
    <div class="side-card">
        <div style="font-family:'Syne',sans-serif;font-size:0.92em;font-weight:700;color:#0f172a;margin-bottom:14px">
            ✅ Do's & ❌ Don'ts
        </div>
        {"".join([f'<div style="font-size:0.82em;color:#065f46;padding:5px 0;border-bottom:1px solid #f1f5f9">✅ {r}</div>'
            for r in (
            ["Take medicines on time","Monitor BP daily","Attend cardiac rehab","Call 108 if chest pain"] if risk=="HIGH"
            else ["Exercise daily","Eat more vegetables","Sleep 7-8 hrs","Monitor vitals weekly"] if risk=="MEDIUM"
            else ["Stay active","Eat balanced meals","Regular checkups","Maintain healthy weight"]
        )])}
        {"".join([f'<div style="font-size:0.82em;color:#dc2626;padding:5px 0;border-bottom:1px solid #f1f5f9">❌ {r}</div>'
            for r in (
            ["Avoid any alcohol","No smoking","No strenuous exercise","Avoid high-sodium food"] if risk=="HIGH"
            else ["Avoid excess alcohol","Reduce salt","No smoking","Limit red meat"] if risk=="MEDIUM"
            else ["Avoid smoking","Limit processed food","Reduce sugary drinks"]
        )])}
    </div>""", unsafe_allow_html=True)

    if st.button("👨‍⚕️ Consult Doctor →", use_container_width=True, type="primary"):
        st.switch_page("pages/5_Doctor.py")
    if st.button("💬 Ask AI Chat →", use_container_width=True):
        st.switch_page("pages/7_Chat.py")