import streamlit as st
import sys
sys.path.append(".")
from utils.hospitals import HOSPITALS

st.set_page_config(page_title="Hospitals — HeartCare AI", page_icon="🏥", layout="wide")

# -------- SIDEBAR --------
with st.sidebar:
    st.title("🫀 HeartCare AI")

    if st.button("🏠 Home"): st.switch_page("app.py")
    if st.button("📝 Intake"): st.switch_page("pages/1_Input_Form.py")
    if st.button("📊 Results"): st.switch_page("pages/2_Results.py")
    if st.button("💡 Recommendations"): st.switch_page("pages/3_Recommendations.py")

    st.markdown("### 🏥 Hospitals (Current Page)")

    if st.button("👨‍⚕️ Doctors"):
        st.switch_page("pages/5_Doctor.py")

# -------- HEADER --------
st.title("🏥 Top Cardiac Hospitals")
st.caption("Best hospitals near you")

hosp_col, side_col = st.columns([3, 1])

# -------- HOSPITAL LIST --------
with hosp_col:
    for i, h in enumerate(HOSPITALS):

        with st.container(border=True):

            col1, col2 = st.columns([3,1])

            # LEFT SIDE
            with col1:
                st.subheader(h["name"])
                st.write(f"📍 {h['address']}")
                st.write(f"📞 {h['phone']} | 🚑 {h['emergency']}")

                st.write(f"⭐ {h['rating']} | 🛏 {h['beds']} beds")
                st.write(f"💰 {h['fee']} | ⏱ {h['wait_time']}")
                st.write(f"📍 Distance: {h['distance']}")

                st.markdown("**Specialities:**")
                st.write(", ".join(h["specialties"]))

                icu = "✅ Cardiac ICU" if h["cardiac_icu"] else "❌ No ICU"
                cath = "✅ Cath Lab" if h["cath_lab"] else "❌ No Cath Lab"

                st.write(icu)
                st.write(cath)

            # RIGHT SIDE
            with col2:
                st.success(h["timings"])
                st.caption(f"{h['trauma_level']} Trauma")

            # BUTTONS
            b1, b2, b3 = st.columns(3)

            with b1:
                if st.button("📅 Book", key=f"book_{i}"):
                    st.success(f"Appointment requested at {h['name']}")

            with b2:
                if st.button("📞 Call", key=f"call_{i}"):
                    st.info(f"Calling {h['phone']}")

            with b3:
                if st.button("🗺 Directions", key=f"dir_{i}"):
                    st.info(f"Opening map for {h['name']}")

# -------- SIDE PANEL --------
with side_col:
    risk = st.session_state.get("risk_level", "MEDIUM")
    prob = st.session_state.get("disease_prob", 0.5)

    st.subheader("Risk Profile")
    st.write(f"Level: **{risk}**")
    st.progress(prob)

    if risk == "HIGH":
        st.error("Emergency consultation needed")
    elif risk == "MEDIUM":
        st.warning("Consult doctor soon")
    else:
        st.success("Low risk")

    st.markdown("---")

    st.error("🚨 Emergency: Call 108")

    if st.button("👨‍⚕️ Find Doctors"):
        st.switch_page("pages/5_Doctor.py")