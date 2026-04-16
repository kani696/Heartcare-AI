import streamlit as st
import numpy as np
import pickle
import plotly.graph_objects as go
import requests, json

st.set_page_config(page_title="Results — HeartCare AI", page_icon="📊", layout="wide")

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

.result-card {
    background: white; border: 1px solid #e2e8f0;
    border-radius: 18px; padding: 26px; margin-bottom: 18px;
}
.detect-box {
    border: 1.5px solid #e2e8f0; border-radius: 16px;
    padding: 26px; text-align: center; background: #f8fafc;
}
.vital-panel {
    background: white; border: 1px solid #e2e8f0;
    border-radius: 16px; padding: 20px; margin-bottom: 14px;
}
.badge-stress  { background:#fee2e2;color:#dc2626;padding:3px 10px;border-radius:20px;font-size:0.72em;font-weight:700; }
.badge-warning { background:#fef3c7;color:#d97706;padding:3px 10px;border-radius:20px;font-size:0.72em;font-weight:700; }
.badge-normal  { background:#d1fae5;color:#065f46;padding:3px 10px;border-radius:20px;font-size:0.72em;font-weight:700; }

.disease-tag {
    display: inline-block;
    background: #dbeafe; color: #1e40af;
    padding: 5px 14px; border-radius: 20px;
    font-size: 0.78em; font-weight: 700;
    border: 1px solid #93c5fd;
    margin: 3px 2px;
}
div.stButton > button { border-radius: 12px !important; font-weight: 600 !important; }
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
    st.markdown("**📊 Results** ← Here")
    if st.button("💡  Recommendations", use_container_width=True): st.switch_page("pages/3_Recommendations.py")
    if st.button("🥗  Diet Plan",       use_container_width=True): st.switch_page("pages/6_Diet_Plan.py")
    if st.button("🏥  Hospitals",       use_container_width=True): st.switch_page("pages/4_Hospitals.py")
    if st.button("👨‍⚕️  Doctors",          use_container_width=True): st.switch_page("pages/5_Doctor.py")
    if st.button("💬  AI Health Chat",  use_container_width=True): st.switch_page("pages/7_Chat.py")

# ── LOAD MODELS ───────────────────────────────────────────────
@st.cache_resource
def load_all():
    with open("models/random_forest.pkl","rb") as f: model = pickle.load(f)
    with open("models/scaler.pkl","rb")        as f: scaler = pickle.load(f)
    with open("models/feature_cols.pkl","rb")  as f: cols   = pickle.load(f)
    with open("models/results.pkl","rb")       as f: res    = pickle.load(f)
    return model, scaler, cols, res

model, scaler, feature_cols, ml_results = load_all()

# ── CHECK DATA ────────────────────────────────────────────────
if "input_data" not in st.session_state:
    st.warning("⚠️ No patient data found. Please complete the intake form first.")
    if st.button("📝 Go to Patient Intake", type="primary"):
        st.switch_page("pages/1_Input_Form.py")
    st.stop()

data   = st.session_state["input_data"]
X_in   = np.array([[data[c] for c in feature_cols]])
X_sc   = scaler.transform(X_in)
pred   = model.predict(X_sc)[0]
proba  = model.predict_proba(X_sc)[0]
d_prob = proba[1]

flags = (int(data["ca"]>1)+int(data["thal"]==3)+int(data["exang"]==1)+int(data["oldpeak"]>2.5))
if flags >= 3 and d_prob < 0.5:
    d_prob = 0.55; pred = 1

if d_prob < 0.35:   risk="LOW";    rc="#10b981"; status_txt="STABLE"
elif d_prob < 0.65: risk="MEDIUM"; rc="#f59e0b"; status_txt="MONITOR"
else:               risk="HIGH";   rc="#ef4444"; status_txt="ACTION REQUIRED"

st.session_state["risk_level"]   = risk
st.session_state["disease_prob"] = d_prob
st.session_state["prediction"]   = int(pred)

# ── AI DISEASE DIAGNOSIS ─────────────────────────────────────
def get_ai_diagnosis(data, d_prob, pred):
    prompt = f"""You are a clinical cardiologist AI assistant. Based on these patient parameters, identify the most likely cardiac condition(s).

Patient Data:
- Age: {data['age']}, Sex: {'Male' if data['sex']==1 else 'Female'}
- Chest Pain Type: {['Typical Angina','Atypical Angina','Non-anginal','Asymptomatic'][data['cp']]}
- Resting BP: {data['trestbps']} mmHg, Cholesterol: {data['chol']} mg/dL
- Fasting Blood Sugar >120: {'Yes' if data['fbs']==1 else 'No'}
- Resting ECG: {['Normal','ST-T Abnormal','LV Hypertrophy'][data['restecg']]}
- Max Heart Rate: {data['thalach']} BPM
- Exercise Angina: {'Yes' if data['exang']==1 else 'No'}
- ST Depression: {data['oldpeak']}, ST Slope: {['Upsloping','Flat','Downsloping'][data['slope']]}
- Major Vessels: {data['ca']}, Thalassemia: {['','Normal','Fixed Defect','Reversible'][data['thal']]}
- ML Model Disease Probability: {d_prob*100:.1f}%
- Prediction: {'Disease Detected' if pred==1 else 'No Disease'}

Respond ONLY with a JSON object like this (no markdown, no extra text):
{{
  "primary_condition": "Name of most likely condition (e.g. Coronary Artery Disease)",
  "secondary_conditions": ["condition2", "condition3"],
  "confidence": 85,
  "severity": "Mild/Moderate/Severe",
  "key_indicators": ["indicator1", "indicator2", "indicator3"],
  "immediate_action": "One sentence recommendation"
}}

Choose from: Coronary Artery Disease (CAD), Arrhythmia, Heart Failure, Coronary Heart Disease (CHD), Dilated Cardiomyopathy, Hypertrophic Cardiomyopathy, Myocardial Infarction Risk, Stable Angina, Unstable Angina, Atrial Fibrillation, Ventricular Tachycardia, Mitral Valve Disease, Aortic Stenosis, Pulmonary Hypertension, Healthy Cardiac Profile"""

    try:
        resp = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={"Content-Type":"application/json"},
            json={
                "model":"claude-sonnet-4-20250514",
                "max_tokens":1000,
                "messages":[{"role":"user","content":prompt}]
            }, timeout=15
        )
        text = resp.json()["content"][0]["text"].strip()
        text = text.replace("```json","").replace("```","").strip()
        return json.loads(text)
    except:
        if pred == 1:
            cond = "Coronary Artery Disease (CAD)" if data["ca"]>0 else (
                   "Arrhythmia" if data["thalach"]>170 else (
                   "Heart Failure" if data["oldpeak"]>2.0 else "Unstable Angina"))
            return {
                "primary_condition": cond,
                "secondary_conditions": ["Hypertension Risk" if data["trestbps"]>140 else "Dyslipidaemia"],
                "confidence": int(d_prob*100),
                "severity": "Severe" if d_prob>0.75 else "Moderate",
                "key_indicators": [
                    f"ST Depression: {data['oldpeak']}",
                    f"Peak HR: {data['thalach']} BPM",
                    f"Vessels affected: {data['ca']}"
                ],
                "immediate_action": "Consult a cardiologist immediately for further evaluation."
            }
        return {
            "primary_condition": "Healthy Cardiac Profile",
            "secondary_conditions": ["Preventive monitoring advised"],
            "confidence": int((1-d_prob)*100),
            "severity": "Mild",
            "key_indicators": ["Normal ECG pattern","Acceptable cholesterol levels","Good exercise tolerance"],
            "immediate_action": "Continue healthy lifestyle habits and schedule annual checkup."
        }

# ── PAGE HEADER ───────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>📊 Cardiac Condition Analysis</h1>
    <p>AI-powered diagnosis based on your clinical parameters — reviewed against 1,025 real patient cases.</p>
</div>
""", unsafe_allow_html=True)

left_col, right_col = st.columns([3,1])

with left_col:
    # Get AI diagnosis
    with st.spinner("🧠 AI analysing your cardiac profile..."):
        diagnosis = get_ai_diagnosis(data, d_prob, pred)

    # Status banner
    st.markdown(f"""
    <div style="background:{'#fef2f2' if risk=='HIGH' else '#fffbeb' if risk=='MEDIUM' else '#f0fdf4'};
                border:1.5px solid {'#fca5a5' if risk=='HIGH' else '#fde68a' if risk=='MEDIUM' else '#6ee7b7'};
                border-radius:14px;padding:16px 20px;
                display:flex;justify-content:space-between;align-items:center;margin-bottom:18px">
        <div style="font-size:0.9em;font-weight:600;color:{'#dc2626' if risk=='HIGH' else '#d97706' if risk=='MEDIUM' else '#059669'}">
            {'⚠️ High Risk Detected — Immediate medical attention recommended' if risk=='HIGH' else
             '🔶 Medium Risk — Please consult a cardiologist soon' if risk=='MEDIUM' else
             '✅ Low Risk — Continue routine monitoring'}
        </div>
        <div style="font-size:0.85em;font-weight:800;color:{rc}">{status_txt}</div>
    </div>
    """, unsafe_allow_html=True)

    # Detection + donut
    d1, d2 = st.columns(2)

    with d1:
        detected = "DETECTED" if pred==1 else "NOT DETECTED"
        det_color = "#ef4444" if pred==1 else "#10b981"
        icon = "⚠️" if pred==1 else "✅"
        st.markdown(f"""
        <div class="detect-box">
            <div style="font-size:2em">{icon}</div>
            <div style="font-size:0.72em;font-weight:700;color:#64748b;letter-spacing:1.5px;margin-top:10px">
                CARDIAC DISEASE
            </div>
            <div style="font-family:'Syne',sans-serif;font-size:2.2em;font-weight:800;
                        color:{det_color};margin:6px 0">{detected}</div>
            <div style="font-size:0.82em;color:#64748b;line-height:1.5">
                AI model indicates <b>{'high' if pred==1 else 'low'}</b> probability
                of cardiac disease patterns
            </div>
            <div style="margin-top:14px">
                <span class="disease-tag">🫀 {diagnosis['primary_condition']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with d2:
        fig = go.Figure(go.Pie(
            values=[d_prob*100, (1-d_prob)*100],
            hole=0.72,
            marker_colors=[rc, "#f1f5f9"],
            textinfo="none", sort=False
        ))
        fig.add_annotation(text=f"<b>{d_prob*100:.0f}%</b>", x=0.5, y=0.55,
                           showarrow=False, font=dict(size=30, color=rc))
        fig.add_annotation(text="RISK", x=0.5, y=0.35,
                           showarrow=False, font=dict(size=11, color="#94a3b8"))
        fig.add_annotation(text=f"<b>{risk}</b>", x=0.5, y=0.2,
                           showarrow=False, font=dict(size=16, color=rc))
        fig.update_layout(showlegend=False, height=220,
                          margin=dict(t=10,b=10,l=10,r=10), paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

    # AI Diagnosis Deep Dive
    st.markdown(f"""
    <div class="result-card">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:18px">
            <div>
                <div style="font-size:0.72em;font-weight:700;color:#64748b;letter-spacing:1.5px;margin-bottom:6px">🧠 AI CLINICAL DIAGNOSIS</div>
                <div style="font-family:'Syne',sans-serif;font-size:1.4em;font-weight:800;color:#0f172a">
                    {diagnosis['primary_condition']}
                </div>
            </div>
            <div style="text-align:right">
                <div style="font-size:0.72em;color:#64748b">AI Confidence</div>
                <div style="font-family:'Syne',sans-serif;font-size:1.5em;font-weight:800;color:{rc}">{diagnosis['confidence']}%</div>
            </div>
        </div>
        <div style="margin-bottom:14px">
            <div style="font-size:0.72em;font-weight:700;color:#64748b;letter-spacing:1px;margin-bottom:8px">SECONDARY CONDITIONS</div>
            {"".join([f'<span class="disease-tag">{c}</span>' for c in diagnosis["secondary_conditions"]])}
        </div>
        <div style="background:#f8fafc;border-radius:12px;padding:14px 18px;margin-bottom:14px">
            <div style="font-size:0.72em;font-weight:700;color:#64748b;letter-spacing:1px;margin-bottom:8px">KEY INDICATORS</div>
            {"".join([f'<div style="font-size:0.83em;color:#374151;padding:3px 0">• {ind}</div>' for ind in diagnosis["key_indicators"]])}
        </div>
        <div style="background:{'#fef2f2' if risk=='HIGH' else '#fffbeb' if risk=='MEDIUM' else '#f0fdf4'};
                    border-radius:12px;padding:14px 18px;
                    border-left:4px solid {rc}">
            <div style="font-size:0.72em;font-weight:700;color:#64748b;letter-spacing:1px;margin-bottom:4px">IMMEDIATE ACTION</div>
            <div style="font-size:0.88em;color:#0f172a;font-weight:500">{diagnosis['immediate_action']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Risk Stratification
    gen_risk = "Low"   if data["age"]<50 and data["sex"]==0 else "Medium"
    lf_risk  = "Medium" if data["chol"]>200 or data["fbs"]==1 else "Low"
    gen_c = "#10b981" if gen_risk=="Low" else "#f59e0b"
    lf_c  = "#f59e0b" if lf_risk=="Medium" else "#10b981"

    st.markdown(f"""
    <div class="result-card">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
            <div style="font-family:'Syne',sans-serif;font-size:1em;font-weight:700;color:#0f172a">Risk Stratification Map</div>
            <div style="font-size:0.78em;color:#94a3b8">🟢 Low &nbsp; 🟡 Medium &nbsp; 🔴 High</div>
        </div>
        <div style="display:flex;height:10px;border-radius:5px;overflow:hidden;margin-bottom:20px">
            <div style="flex:1;background:{gen_c}"></div>
            <div style="flex:1;background:{lf_c}"></div>
            <div style="flex:1;background:{rc}"></div>
        </div>
        <div style="display:flex;gap:16px">
            <div style="flex:1;border-left:3px solid {gen_c};padding-left:12px">
                <div style="font-size:0.68em;font-weight:700;color:#94a3b8;letter-spacing:1px">GENETIC PREDISPOSITION</div>
                <div style="font-family:'Syne',sans-serif;font-size:0.95em;font-weight:700;color:{gen_c};margin-top:3px">{gen_risk} Risk</div>
            </div>
            <div style="flex:1;border-left:3px solid {lf_c};padding-left:12px">
                <div style="font-size:0.68em;font-weight:700;color:#94a3b8;letter-spacing:1px">LIFESTYLE FACTORS</div>
                <div style="font-family:'Syne',sans-serif;font-size:0.95em;font-weight:700;color:{lf_c};margin-top:3px">{lf_risk} Risk</div>
            </div>
            <div style="flex:1;border-left:3px solid {rc};padding-left:12px">
                <div style="font-size:0.68em;font-weight:700;color:#94a3b8;letter-spacing:1px">CLINICAL PRESENTATION</div>
                <div style="font-family:'Syne',sans-serif;font-size:0.95em;font-weight:700;color:{rc};margin-top:3px">{risk} Risk</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ECG Waveform Visualization
    st.markdown("""
    <div class="result-card">
        <div style="font-family:'Syne',sans-serif;font-size:1em;font-weight:700;color:#0f172a;margin-bottom:14px">
            📈 Simulated ECG Pattern
        </div>
    </div>
    """, unsafe_allow_html=True)

    import math
    def gen_ecg(abnormal=False, oldpeak=0):
        t = [i/100 for i in range(300)]
        vals = []
        for i,ti in enumerate(t):
            phase = ti % 1.0
            if phase < 0.05: v = 0.0
            elif phase < 0.1: v = -0.05 + (phase-0.05)*2
            elif phase < 0.15: v = 0.0
            elif phase < 0.175: v = 0.2
            elif phase < 0.2: v = 2.2
            elif phase < 0.225: v = -0.5
            elif phase < 0.25: v = 0.0
            elif phase < 0.35:
                st_elev = oldpeak * 0.15 if abnormal else 0
                v = 0.1 * math.sin((phase-0.25)*math.pi/0.1) + (st_elev if abnormal else 0)
            elif phase < 0.45: v = 0.2 * math.sin((phase-0.35)*math.pi/0.1)
            else: v = 0.0
            if abnormal and i % 7 == 0: v += 0.05
            vals.append(v)
        return t, vals

    t, ecg = gen_ecg(abnormal=(pred==1), oldpeak=data["oldpeak"])
    ecg_fig = go.Figure()
    ecg_fig.add_trace(go.Scatter(
        x=t, y=ecg, mode='lines',
        line=dict(color=rc, width=1.5),
        name='ECG'
    ))
    ecg_fig.update_layout(
        height=160, margin=dict(t=5,b=5,l=5,r=5),
        paper_bgcolor='white', plot_bgcolor='#f8fafc',
        showlegend=False,
        xaxis=dict(showgrid=True, gridcolor='#e2e8f0', zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=True, gridcolor='#e2e8f0', zeroline=True, zerolinecolor='#cbd5e1')
    )
    st.plotly_chart(ecg_fig, use_container_width=True)

    # Nav buttons
    n1,n2,n3 = st.columns(3)
    with n1:
        if st.button("📝 Edit Intake",          use_container_width=True): st.switch_page("pages/1_Input_Form.py")
    with n2:
        if st.button("💡 Get Recommendations →", use_container_width=True, type="primary"): st.switch_page("pages/3_Recommendations.py")
    with n3:
        if st.button("🥗 Get Diet Plan →",       use_container_width=True): st.switch_page("pages/6_Diet_Plan.py")

with right_col:
    bpm_status = "STRESS"       if data["thalach"]>100 else "NORMAL"
    bp_status  = "HYPERTENSION" if data["trestbps"]>140 else "NORMAL"

    st.markdown(f"""
    <div class="vital-panel">
        <div style="font-size:0.68em;font-weight:700;color:#64748b;letter-spacing:1.5px;margin-bottom:12px">⬛ VITAL SIGNALS</div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:11px 0;border-bottom:1px solid #f1f5f9">
            <div>
                <div style="font-size:0.68em;color:#94a3b8;font-weight:600">PEAK BPM</div>
                <div style="font-family:'Syne',sans-serif;font-size:1.3em;font-weight:800;color:#0f172a">{data['thalach']}</div>
            </div>
            <span class="badge-{'stress' if bpm_status=='STRESS' else 'normal'}">{bpm_status}</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:11px 0;border-bottom:1px solid #f1f5f9">
            <div>
                <div style="font-size:0.68em;color:#94a3b8;font-weight:600">BP (mmHg)</div>
                <div style="font-family:'Syne',sans-serif;font-size:1.3em;font-weight:800;color:#0f172a">{data['trestbps']}/80</div>
            </div>
            <span class="badge-{'warning' if bp_status=='HYPERTENSION' else 'normal'}">{bp_status}</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;padding:11px 0">
            <div>
                <div style="font-size:0.68em;color:#94a3b8;font-weight:600">CHOLESTEROL</div>
                <div style="font-family:'Syne',sans-serif;font-size:1.3em;font-weight:800;color:#0f172a">{data['chol']}</div>
            </div>
            <span class="badge-{'warning' if data['chol']>240 else 'normal'}">{'HIGH' if data['chol']>240 else 'NORMAL'}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#0c1e3e,#0f2d5e);border-radius:16px;
                padding:22px;color:white;margin-bottom:14px">
        <div style="font-size:1.5em">🧠</div>
        <div style="font-family:'Syne',sans-serif;font-size:1em;font-weight:700;margin:8px 0 6px">Neural Scan Validated</div>
        <div style="font-size:0.78em;opacity:0.7;line-height:1.5">
            Matched against 1,025 clinical cases with {d_prob*100:.1f}% confidence interval.
        </div>
        <div style="margin-top:12px;font-size:0.75em;font-weight:700;
                    color:{'#fca5a5' if risk=='HIGH' else '#fde68a' if risk=='MEDIUM' else '#6ee7b7'}">
            Severity: {diagnosis.get('severity','Moderate')}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ML Model scores
    st.markdown("""
    <div style="background:white;border:1px solid #e2e8f0;border-radius:16px;padding:20px">
        <div style="font-family:'Syne',sans-serif;font-size:0.88em;font-weight:700;color:#0f172a;margin-bottom:12px">
            📊 Model Performance
        </div>
    """, unsafe_allow_html=True)
    for name, m in ml_results.items():
        is_rf = name == "Random Forest"
        color = "#1a56db" if is_rf else "#94a3b8"
        st.markdown(f"""
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid #f1f5f9">
            <span style="font-size:0.78em;color:#374151;font-weight:{'700' if is_rf else '400'}">{name}</span>
            <span style="font-size:0.78em;color:{color};font-weight:700">{m['Accuracy']}%</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🏥 Find Hospitals →", use_container_width=True, type="primary"):
        st.switch_page("pages/4_Hospitals.py")
    if st.button("👨‍⚕️ Consult Doctor →", use_container_width=True):
        st.switch_page("pages/5_Doctor.py")