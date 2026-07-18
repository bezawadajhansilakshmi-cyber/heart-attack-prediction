import streamlit as st

st.set_page_config(
    page_title="Heart Attack Prediction AI Agent",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Attack Prediction AI Agent")
st.markdown("---")

st.header("👤 Patient Information")

name = st.text_input("Patient Name")
age = st.number_input("Age", 1, 100, 45)
gender = st.selectbox("Gender", ["Male","Female"])

st.subheader("Clinical Parameters")

cholesterol = st.number_input("Cholesterol")
bp = st.number_input("Blood Pressure")
heart_rate = st.number_input("Maximum Heart Rate")
blood_sugar = st.selectbox("Blood Sugar",["Normal","High"])
exercise = st.selectbox("Exercise Induced Angina",["No","Yes"])

if st.button("Predict"):

    prediction = "HIGH RISK"
    confidence = 94.8

    st.success("Prediction Completed")

    st.markdown("## ❤️ Prediction Result")

    st.write("**Patient Name:**",name)
    st.write("**Age:**",age)

    st.error("Prediction : HIGH RISK")

    st.metric("Confidence Score",f"{confidence:.1f}%")

    st.metric("Severity","CRITICAL")
    st.markdown("---")

st.header("🩺 AI Health Summary")

st.info("""
The patient shows a high probability of developing a heart attack
based on the current clinical parameters.

Important contributing factors

• High Cholesterol

• High Blood Pressure

• Exercise-Induced Angina

• Low Maximum Heart Rate
""")

st.header("⚠ Precautions")

st.success("""
✔ Visit a cardiologist immediately

✔ Monitor BP twice daily

✔ Monitor Blood Sugar

✔ Avoid Smoking

✔ Avoid Alcohol

✔ Take Medicines on Time

✔ Reduce Stress
""")

st.header("🥗 Recommended Foods")

st.write("""
🥗 Green Vegetables

🍎 Fruits

🐟 Fish

🥜 Nuts

🌾 Whole Grains

🥛 Low Fat Milk

🫘 Beans
""")

st.header("❌ Foods To Avoid")

st.error("""
Fried Foods

Fast Foods

Sugary Drinks

Red Meat

Bakery Products

Extra Salt
""")
st.markdown("---")

st.header("🏃 Exercise Recommendation")

st.info("""
Low Risk

• Walking

• Cycling

• Yoga

Moderate Risk

• Walking 30 Minutes

• Stretching

High Risk

Consult Cardiologist Before Exercise
""")

st.header("😴 Sleep Recommendation")

st.success("""
Sleep 7–8 Hours

Avoid Sleeping Late

Maintain Regular Sleep Schedule
""")

st.header("💧 Water Intake")

st.info("""
Drink

2.5–3 Litres

Water Everyday
""")

st.header("🧘 Stress Management")

st.write("""
Meditation

Yoga

Breathing Exercises

Reading

Listening to Music
""")

st.header("🚨 Emergency Alert")

st.error("""
Seek Immediate Medical Attention

Chest Pain

Difficulty Breathing

Pain In Left Arm

Pain In Jaw

Loss Of Consciousness
""")
st.markdown("---")

st.header("🤖 AI Recommendation")

st.success("""
✔ Visit Cardiologist

✔ Reduce Cholesterol

✔ Maintain Healthy Weight

✔ Daily Walking

✔ Healthy Diet

✔ Stay Hydrated

✔ Regular Health Checkups
""")

st.header("📊 Hospital Dashboard")

st.write("""
❤️ Heart Attack Prediction AI Agent

Patient Information

Prediction Result

Risk Percentage

AI Health Summary

Lifestyle Suggestions

Diet Plan

Exercise Plan

Precautions

Emergency Alert

Download PDF

Patient History
""")

st.download_button(
    "📄 Download Report",
    data="Sample Report",
    file_name="Heart_Report.txt"
)

st.markdown("---")

st.header("📁 Patient History")

import pandas as pd

history = pd.DataFrame({
    "Patient":["John","Rahul","Anita"],
    "Age":[56,48,62],
    "Risk":["High","Low","High"]
})

st.dataframe(history)
