import streamlit as st
import requests

st.title("Iris Flower Classifier")
st.write("Enter the measurements of the flower to predict its species:")

sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, value=5.1)
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, value=3.5)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, value=1.4)
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, value=0.2)

if st.button("Predict"):
    payload = {
        "feature_array": [
            float(sepal_length),
            float(sepal_width),
            float(petal_length),
            float(petal_width)
        ]
    }
    
    try:
        response = requests.post("http://api:8000/predict", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            pred_data = result.get("prediction", {})
            class_name = pred_data.get("class_name", "Unknown")
            
            st.success(f"Predicted Species: **{class_name}**")
        else:
            st.error(f"Error from API ({response.status_code}): {response.text}")
    except Exception as e:
        st.error(f"Failed to connect to API: {e}")