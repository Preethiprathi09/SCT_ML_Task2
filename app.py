import streamlit as st
import pandas as pd

# File uploader in Streamlit
uploaded_file = st.file_uploader("Choose your CSV file", type="csv")

if uploaded_file is not None:
    # Load the CSV
    df = pd.read_csv(uploaded_file)
    
    # Show the original columns for debugging
    st.write("Original Columns:", df.columns.tolist())
    
    # Standardize column names: strip spaces, lowercase, replace spaces with underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    st.write("Cleaned Columns:", df.columns.tolist())
    
    # Define the features you want
    features = ['annual_income', 'spending_score']  # update this list if needed
    
    # Check which features are actually present in the DataFrame
    available_features = [f for f in features if f in df.columns]
    
    if not available_features:
        st.error("None of the requested features are in the uploaded file.")
    else:
        X = df[available_features]
        st.write("Selected Features DataFrame:")
        st.dataframe(X)
