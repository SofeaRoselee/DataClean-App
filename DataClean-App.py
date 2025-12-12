import streamlit as st
import pandas as pd
import io

st.title("🧹 Data Cleaning App")

uploaded_file = st.file_uploader("Upload your CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    # Load file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.subheader("🔍 Preview of Dataset")
    st.dataframe(df.head())
    
    st.subheader("📌 Missing Values")
    st.write(df.isnull().sum())

    st.subheader("📌 Duplicate Records")
    st.write(f"Total Duplicates: {df.duplicated().sum()}")

    st.write("---")
    st.subheader("🛠 Data Cleaning Options")

    # A. Remove missing values
    if st.button("Remove Missing Values"):
        df = df.dropna()
        st.success("Missing values removed!")

    # B. Handling missing values
    st.subheader("Fill Missing Values")

    fill_option = st.selectbox(
        "Select fill method:",
        ["None", "Fill with Mean", "Fill with Median", "Fill with Mode", "Fill with 0", "Custom Value"]
    )

    if fill_option != "None":
        if fill_option == "Fill with Mean":
            df = df.fillna(df.mean(numeric_only=True))
        elif fill_option == "Fill with Median":
            df = df.fillna(df.median(numeric_only=True))
        elif fill_option == "Fill with Mode":
            df = df.fillna(df.mode().iloc[0])
        elif fill_option == "Fill with 0":
            df = df.fillna(0)
        elif fill_option == "Custom Value":
            custom_value = st.text_input("Enter your value")
            if custom_value:
                df = df.fillna(custom_value)

        st.success("Missing values handled!")

    st.write("---")

    # C. Remove duplicates
    if st.button("Remove Duplicate Rows"):
        df = df.drop_duplicates()
        st.success("Duplicate rows removed!")

    st.write("---")

    st.subheader("📥 Download Cleaned File")

    to_csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Cleaned CSV",
        data=to_csv,
        file_name="cleaned_file.csv",
        mime="text/csv"
    )
