# app/dashboard.py
import streamlit as st
import requests

API_URL = "https://iris-flower-classifier-zwa6.onrender.com/"  # change this later when deployed

st.set_page_config(page_title="Iris Classifier", page_icon="🌸")
st.title("🌸 Iris Flower Classifier")
st.write("Enter flower measurements below to predict the species.")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1)
        sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1)
    with col2:
        petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1)
        petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1)

    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=5)

        if response.status_code == 200:
            result = response.json()
            st.success(f"Prediction: **{result['class_name']}**")
            st.write(f"Confidence: {result['confidence'] * 100:.1f}%")
        else:
            # This branch handles invalid input errors from the API
            st.error(f"Invalid input — the API rejected this request (status {response.status_code}).")
            st.json(response.json())

    except requests.exceptions.ConnectionError:
        st.error("Could not reach the API. Is the backend server running?")
    except requests.exceptions.Timeout:
        st.error("The request timed out. Try again.")
