import streamlit as st
import joblib
import pandas as pd
from collections import Counter
import math

# Load trained model
rf_model = joblib.load("trained_model.pkl")  # Make sure .pkl file is in same folder

# Feature extraction function
def extract_features(ciphertext):
    char_list = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
    counts = Counter(ciphertext)
    char_freq = [counts.get(c,0) for c in char_list]
    length = len(ciphertext)
    lns = float(length) if length != 0 else 1
    entropy = -sum(count/lns * math.log2(count/lns) for count in counts.values()) if length > 0 else 0
    features = char_freq + [length, entropy]
    df = pd.DataFrame([features], columns=list(char_list)+['Length','Entropy'])
    return df

# Prediction function
def predict_algorithm(ciphertext):
    features_df = extract_features(ciphertext)
    prediction = rf_model.predict(features_df)[0]
    return prediction

# Streamlit UI
st.title("🔐 Ciphertext Algorithm Predictor")
st.write("This app predicts which encryption algorithm was used to generate a given ciphertext.")

ciphertext_input = st.text_area("Enter Ciphertext:")

if st.button("Predict"):
    if ciphertext_input.strip() == "":
        st.warning("Please enter some ciphertext.")
    else:
        try:
            result = predict_algorithm(ciphertext_input)
            st.success(f"Predicted Algorithm: {result}")
        except Exception as e:
            st.error(f"Error: {str(e)}")
