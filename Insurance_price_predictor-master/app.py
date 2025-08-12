import streamlit as st
import pickle
import numpy as np

with open('model.pkl', 'rb') as file:
    model = pickle.load(file)



st.title("Medical Insurance Cost Predictor 💰")
st.write("Enter the details below to estimate your insurance charges.")


age = st.slider("Age", 18, 100, 25)
sex = st.selectbox("Gender", ["Male", "Female"])
bmi = st.number_input("BMI (Body Mass Index)", 10.0, 60.0, 25.0)
children = st.selectbox("Number of Children", list(range(6)))
smoker = st.selectbox("Do you smoke?", ["Yes", "No"])
region = st.selectbox("Region", ["northeast", "northwest", "southeast", "southwest"])


sex = 1 if sex == "Female" else 0
smoker = 1 if smoker == "Yes" else 0


region_northwest = 1 if region == "northwest" else 0
region_southeast = 1 if region == "southeast" else 0
region_southwest = 1 if region == "southwest" else 0


input_data = np.array([[age, sex, bmi, children, smoker,
                        region_northwest, region_southeast, region_southwest]])


if st.button("Predict Insurance Cost"):
    prediction = model.predict(input_data)[0]
    st.success(f"💸 Estimated Insurance Cost: ₹{prediction:,.2f}")
