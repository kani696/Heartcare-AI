import streamlit as st

st.set_page_config(page_title="AI Health Chat — HeartCare AI", page_icon="💬", layout="wide")

# ---------------- SESSION ----------------
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

risk = st.session_state.get("risk_level", "MEDIUM")

# ---------------- SMART LOCAL AI ----------------
def local_ai_reply(question, risk):
    q = question.lower()

    # ---- RISK / REDUCTION ----
    if "risk" in q or "reduce" in q or "prevent" in q:
        return f"""
To reduce your heart risk (currently {risk}):

1. 🥗 Eat healthy  
   - Avoid fried & oily food  
   - Eat fruits, vegetables, oats  

2. 🏃 Exercise daily  
   - 30 minutes walking or light workout  

3. 🧂 Reduce salt  
   - Helps control blood pressure  

4. 🚭 Avoid smoking & alcohol  

5. 😌 Manage stress  
   - Try meditation or yoga  

6. 🩺 Regular checkups  

⚠️ This is general advice. Please consult a cardiologist for personalized care.
"""

    # ---- HEART HEALTH ----
    elif "heart health" in q or "how is my heart" in q:
        return f"""
Your current heart risk level is {risk}.

Meaning:
- LOW → Healthy  
- MEDIUM → Needs improvement  
- HIGH → Needs attention  

Focus on diet, exercise, and monitoring.

Consult a doctor for proper evaluation.
"""

    # ---- DIAGNOSIS ----
    elif "diagnosis" in q:
        return f"""
Based on your data, your risk level is {risk}.

This is NOT a confirmed diagnosis.  
It only shows probability.

Please consult a cardiologist for accurate diagnosis.
"""

    # ---- BP ----
    elif "bp" in q or "blood pressure" in q:
        return """
To control BP:
- Reduce salt intake  
- Exercise regularly  
- Avoid stress  
- Maintain healthy weight  
"""

    # ---- CHOLESTEROL ----
    elif "cholesterol" in q:
        return """
To reduce cholesterol:
- Avoid fried foods  
- Eat oats, nuts, fruits  
- Exercise regularly  
"""

    # ---- EXERCISE ----
    elif "exercise" in q:
        return """
Safe exercises:
- Walking  
- Light jogging  
- Yoga  

Avoid heavy workouts without doctor advice.
"""

    # ---- DIET ----
    elif "food" in q or "diet" in q:
        return """
Healthy diet:
- Fruits & vegetables  
- Whole grains  
- Low oil food  

Avoid junk, fried, and processed foods.
"""

    # ---- DEFAULT ----
    else:
        return """
I can help you with:
- Heart risk  
- BP  
- Cholesterol  
- Diet  
- Exercise  

Try asking something like:
"What should I do to reduce my heart risk?"
"""

# ---------------- UI ----------------
st.title("💬 AI Health Chat")
st.caption("Ask anything about your heart health")

# -------- DISPLAY CHAT --------
for msg in st.session_state.chat_messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# -------- INPUT --------
user_input = st.chat_input("Ask about your heart health...")

if user_input:
    st.session_state.chat_messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner("Thinking..."):
        reply = local_ai_reply(user_input, risk)

    st.session_state.chat_messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()

# -------- SIDEBAR --------
st.sidebar.markdown("### Your Risk")
st.sidebar.write(f"Level: {risk}")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.chat_messages = []
    st.rerun()