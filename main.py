import streamlit as st
import pandas as pd
import requests
from io import BytesIO

prediction_endpoint = "http://127.0.0.1:5000/predict"

st.title("Text Sentiment Predictor")

uploaded_file = st.file_uploader(
    "Choose a CSV file for bulk prediction - Upload the file and click on Predict",
    type="csv",
)

user_input = st.text_input("Enter text and click on Predict", "")

if st.button("Predict"):
    if uploaded_file is not None:
        file = {"file": uploaded_file}
        response = requests.post(prediction_endpoint, files=file)

        response_bytes = BytesIO(response.content)
        response_df = pd.read_csv(response_bytes)

        st.write(response_df)

        st.download_button(
            label="Download Predictions",
            data=response_bytes,
            file_name="Predictions.csv",
            key="result_download_button",
        )

    elif user_input.strip() != "":
        response = requests.post(prediction_endpoint, json={"text": user_input})
        result = response.json()
        if "prediction" in result:
            st.write(f"Predicted sentiment: {result['prediction']}")
        else:
            st.error(f"Error: {result.get('error', 'Unknown error')}")
    else:
        st.warning("Please enter text or upload a CSV file before predicting.")