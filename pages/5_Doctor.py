import streamlit as st
import sys
sys.path.append(".")
from utils.hospitals import DOCTORS

st.set_page_config(page_title="Doctors — HeartCare AI", page_icon="👨‍⚕️", layout="wide")

# -------- SIDEBAR --------
with st.sidebar:
    st.title("🫀 HeartCare AI")

    if st.button("🏠 Home"): st.switch_page("app.py")
    if st.button("📝 Intake"): st.switch_page("pages/1_Input_Form.py")
    if st.button("📊 Results"): st.switch_page("pages/2_Results.py")
    if st.button("💡 Recommendations"): st.switch_page("pages/3_Recommendations.py")
    if st.button("🏥 Hospitals"): st.switch_page("pages/4_Hospitals.py")

    st.markdown("### 👨‍⚕️ Doctors (Current Page)")

# -------- HEADER --------
st.title("👨‍⚕️ Top Cardiologists")
st.caption("Specialists matched to your health profile")

doc_col, side_col = st.columns([3, 1])

# -------- DOCTOR LIST --------
with doc_col:
    for i, doc in enumerate(DOCTORS):

        with st.container(border=True):

            col1, col2 = st.columns([3,1])

            # LEFT SIDE
            with col1:
                st.subheader(doc["name"])
                st.write(doc["title"])
                st.write(f"🏥 {doc['hospital']}")
                st.write(f"🎓 {doc['qualification']}")

                status = "🟢 Available Now" if doc["available"] else f"🟡 Next: {doc['next_slot']}"
                st.write(status)

                st.write(f"⭐ {doc['rating']} ({doc['reviews']} reviews)")
                st.write(f"⏳ {doc['experience']}")
                st.write(f"💰 {doc['fee']}")

                st.markdown("**Specialisations:**")
                st.write(", ".join(doc["specializations"]))

                st.write(f"🗓 Next Slot: {doc['next_slot']}")
                st.write(f"🗣 {' · '.join(doc['languages'])}")

            # RIGHT SIDE
            with col2:
                if doc["available"]:
                    st.success("Available")
                else:
                    st.warning("Busy")

            # BUTTONS
            b1, b2, b3 = st.columns(3)

            with b1:
                if st.button("📅 Book", key=f"book_d{i}"):
                    st.success(f"Appointment booked with {doc['name']}")

            with b2:
                if st.button("🎥 Video", key=f"video_d{i}"):
                    st.info(f"Starting video consult with {doc['name']}")

            with b3:
                if st.button("👤 Profile", key=f"profile_d{i}"):
                    st.info(f"{doc['name']} | {doc['experience']} | {doc['qualification']}")

# -------- SIDE PANEL --------
with side_col:

    risk = st.session_state.get("risk_level", "MEDIUM")
    prob = st.session_state.get("disease_prob", 0.5)

    st.subheader("Risk Profile")
    st.write(f"Level: **{risk}**")
    st.progress(prob)

    if risk == "HIGH":
        st.error("Immediate consultation needed")
    elif risk == "MEDIUM":
        st.warning("Routine consultation advised")
    else:
        st.success("Low risk")

    st.markdown("---")

    st.error("🚨 Emergency: Call 108")

    if st.button("🏥 Find Hospitals"):
        st.switch_page("pages/4_Hospitals.py")