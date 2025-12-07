import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="CSV Inspector", layout="wide")
st.title("🚀 Robust CSV Inspector")
st.markdown("Upload any CSV and get instant professional analysis")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    st.write(f"**File:** {uploaded_file.name} | **Size:** {df.shape[0]:,} rows × {df.shape[1]} columns")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Data Types**")
        st.dataframe(df.dtypes, use_container_width=True)
        
        st.write("**Missing Values**")
        missing = df.isna().sum()
        missing_percent = (missing / len(df)) * 100
        missing_df = pd.DataFrame({"Count": missing, "%": missing_percent.round(2)})
        try:
            st.dataframe(missing_df.style.background_gradient(cmap='Reds'), use_container_width=True)
        except ImportError:
            st.dataframe(missing_df, use_container_width=True)
            st.caption("Want red highlighting? Run: pip install matplotlib")    
    with col2:
        st.write("**Sample Rows**")
        st.dataframe(df.sample(min(10, len(df))), use_container_width=True)
    
    st.write("**Statistics**")
    st.dataframe(df.describe(include='all'), use_container_width=True)
    
    # Add download button for the report
    csv = df.to_csv(index=False)
    st.download_button("Download cleaned CSV", csv, "cleaned.csv", "text/csv")