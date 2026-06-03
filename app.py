import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Energy Consumption EDA", layout="wide")
st.title("Energy Consumption Exploratory Data Analysis")

upload_file = st.file_uploader("Upload your CSV file", type=["csv"])
if upload_file is not None:
    df = pd.read_csv(upload_file)
    st.subheader("Data Preview:")
    st.dataframe(df.head())


    st.subheader("Dataset shape and data types:")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Shape of the dataset:")
        st.write(df.shape)
    with col2:
        st.subheader("Data types of each column:")
        st.write(df.dtypes.astype(str))

    st.subheader("Summary Statistics:")
    st.write(df.describe())

    st.subheader("Missing Values:")
    st.write(df.isnull().sum())

    st.subheader("Correlation Heatmap:")
    numeric_df = df.select_dtypes(include=[np.number])
    corr = numeric_df.corr()
    figure, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
    st.pyplot(figure)
    st.subheader("visualization of energy consumption over time:")
    num_cols = list(numeric_df.columns)
    colx=st.selectbox("Select the column for x-axis", num_cols)
    coly=st.selectbox("Select the column for y-axis", num_cols)
    chart_type = st.selectbox("Select the chart type", ["Line Chart", "Bar Chart", "Scatter Plot"])
    if chart_type == "Line Chart":
        fig, ax = plt.subplots()
        sns.lineplot(data=df, x=colx, y=coly, ax=ax)
        st.pyplot(fig)
    elif chart_type == "Bar Chart":
        fig, ax = plt.subplots()
        sns.barplot(data=df, x=colx, y=coly, ax=ax)
        st.pyplot(fig)
    elif chart_type == "Scatter Plot":
        fig, ax = plt.subplots()
        sns.scatterplot(data=df, x=colx, y=coly, ax=ax)
        st.pyplot(fig)
else:
    st.info("Please upload a CSV file to perform EDA.")
