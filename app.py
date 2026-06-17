import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Dataset Analyzer", layout="wide")

st.title("📊 Universal Dataset Analyzer & Visualizer")

# --- File Upload ---
uploaded_file = st.file_uploader("Upload your dataset", type=["csv", "xlsx", "json"])

if uploaded_file:
    # --- Read File ---
    file_type = uploaded_file.name.split(".")[-1]
    if file_type == "csv":
        df = pd.read_csv(uploaded_file)
    elif file_type == "xlsx":
        df = pd.read_excel(uploaded_file)
    elif file_type == "json":
        df = pd.read_json(uploaded_file)
    else:
        st.error("Unsupported file format")
        st.stop()

    st.success("✅ Dataset Loaded Successfully!")

    # --- Show Data ---
    st.subheader("Preview of Dataset")
    st.dataframe(df.head())

    # --- Basic Info ---
    st.subheader("Dataset Summary")
    st.write("Shape:", df.shape)
    st.write("Columns:", list(df.columns))
    st.write("Missing Values:", df.isnull().sum().sum())
    st.write("Data Types:", df.dtypes)

    # --- Descriptive Statistics ---
    st.subheader("Descriptive Statistics")
    st.write(df.describe(include="all"))

    # --- Column Selection ---
    st.sidebar.header("Visualization Options")
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=np.number).columns.tolist()

    plot_type = st.sidebar.selectbox("Choose Plot Type", ["Histogram", "Boxplot", "Scatterplot", "Correlation Heatmap", "Countplot"])
    
    if plot_type == "Histogram":
        col = st.sidebar.selectbox("Select Numeric Column", numeric_cols)
        fig, ax = plt.subplots()
        sns.histplot(df[col], kde=True, ax=ax)
        st.pyplot(fig)

    elif plot_type == "Boxplot":
        col = st.sidebar.selectbox("Select Numeric Column", numeric_cols)
        fig, ax = plt.subplots()
        sns.boxplot(x=df[col], ax=ax)
        st.pyplot(fig)

    elif plot_type == "Scatterplot":
        x_col = st.sidebar.selectbox("X-axis", numeric_cols)
        y_col = st.sidebar.selectbox("Y-axis", numeric_cols)
        fig, ax = plt.subplots()
        sns.scatterplot(x=df[x_col], y=df[y_col], ax=ax)
        st.pyplot(fig)

    elif plot_type == "Correlation Heatmap":
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(df.corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

    elif plot_type == "Countplot":
        col = st.sidebar.selectbox("Select Categorical Column", categorical_cols)
        fig, ax = plt.subplots()
        sns.countplot(x=df[col], ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

else:
    st.info("👆 Upload a dataset to get started.")
