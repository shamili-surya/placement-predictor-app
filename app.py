import streamlit as st
import joblib
import numpy as np

# Streamlit UI setup
st.set_page_config(page_title="Placement Predictor", page_icon="🎓")
st.title("🎓 Placement Prediction System")
st.markdown("Check your placement chances based on your **skills** and profile – not just CGPA!")

# Load the model (still used but given lower priority)
model = joblib.load("placement_model.pkl")

# 🎯 Input Fields
cgpa = st.slider("📚 CGPA (out of 10)", 5.0, 10.0, 7.5)
internships = st.number_input("💼 Internships Done", 0, 5, step=1)
projects = st.number_input("🛠️ Projects Completed", 0, 10, step=1)
comm_score = st.slider("🗣️ Communication Skills", 1.0, 10.0, 7.0)
aptitude_score = st.slider("🧠 Aptitude Skills", 1.0, 10.0, 7.0)

tech_skills = st.text_input("💻 Technical Skills (comma-separated)", placeholder="e.g., Python, SQL, ML")
certifications = st.number_input("📜 Certifications Earned", 0, 10, step=1)
problem_solving = st.slider("🧩 Problem Solving Skills", 1.0, 10.0, 7.0)

english_proficiency = st.selectbox("🗨️ English Proficiency", ["Beginner", "Intermediate", "Fluent"])
leadership = st.checkbox("👑 Leadership Experience (Team/Club Lead)?")

# Predict Button
if st.button("🔮 Predict Placement"):
    # 💡 Scoring system based on your skill-first priority
    score = 0

    # Skills & Soft factors (high weight)
    if comm_score >= 7: score += 1
    if aptitude_score >= 7: score += 1
    if problem_solving >= 7: score += 1
    if english_proficiency == "Fluent": score += 1
    if leadership: score += 1

    # Hard skills & experience (moderate weight)
    if certifications >= 2: score += 1
    if len(tech_skills.split(",")) >= 3: score += 1
    if internships >= 1: score += 1
    if projects >= 2: score += 1

    # CGPA (lower priority)
    if cgpa >= 7: score += 0.5

    # 🎯 Final decision
    if score >= 6:
        st.success("🎉 You're highly likely to be placed! Skills speak louder than marks!")
    elif 4 <= score < 6:
        st.warning("⚠️ You have potential! Just improve a bit more to guarantee placement.")
    else:
        st.error("😔 Placement not guaranteed. Focus more on upskilling and confidence!")

    # 📋 Feedback
    st.markdown("### 🔁 Suggestions:")
    if comm_score < 7:
        st.markdown("- 🗣️ Improve your communication skills (mock interviews, presentations)")
    if aptitude_score < 7:
        st.markdown("- 🧠 Practice aptitude via online tests regularly")
    if problem_solving < 7:
        st.markdown("- 🧩 Solve coding problems daily (LeetCode, HackerRank)")
    if english_proficiency != "Fluent":
        st.markdown("- 🗨️ Improve spoken English (watch content, speak more)")
    if not leadership:
        st.markdown("- 👑 Take part in college clubs or lead mini-projects")
    if certifications < 2:
        st.markdown("- 📜 Earn at least 2 certifications in your domain")
    if len(tech_skills.split(",")) < 3:
        st.markdown("- 💻 Learn more technical skills relevant to your career goal")

# Footer
st.markdown("---")
st.caption("Made with ❤️ by Shammu — where CGPA is just a number, but skills are your superpower 💪🎓")
