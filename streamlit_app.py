import streamlit as st
import joblib

model = joblib.load("house_model.pkl")

st.title("🏡 Intelligent House Price Estimator")
beds = st.number_input("Bedrooms", min_value=1)
baths = st.number_input("Bathrooms", min_value=1)
sqft = st.number_input("Square Feet", min_value=100)

if st.button("Estimate Price"):
    prediction = model.predict([[beds, baths, sqft]])
    st.success(f"Estimated Price: ${prediction[0]:,.2f}")