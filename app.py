import pandas as pd
import streamlit as st

st.title("Student Dropout Prediction System")

# Load dataset
df = pd.read_csv("data.csv", sep=';')

# Clean column names (strip extra spaces/tabs)
df.columns = df.columns.str.strip()

# Show dataset columns for debugging
st.write("Columns detected:", df.columns.tolist())

# Display dataset
st.subheader("Dataset Preview")
st.write(df.head())

# User Input
st.subheader("Enter Student Details")

# Dictionary to store user inputs
user_input = {}

# Loop through columns and create widgets dynamically
for col in df.columns:
    if df[col].dtype == 'object':  # Categorical/text columns
        user_input[col] = st.selectbox(col, df[col].unique())
    elif df[col].dtype in ['int64', 'float64']:  # Numeric columns
        min_val = int(df[col].min())
        max_val = int(df[col].max())
        user_input[col] = st.number_input(col, min_value=min_val, max_value=max_val, value=min_val)
    else:
        st.write(f"Skipping column {col} (unknown type)")

# Predict button
if st.button("Predict Dropout"):
    st.write("Entered Student Details:")
    st.write(user_input)
    st.success("Prediction will be shown here.")
