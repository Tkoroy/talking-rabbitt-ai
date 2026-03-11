import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Talking Rabbitt", layout="wide")

st.title("Talking Rabbitt 🐰")
st.subheader("Conversational Business Intelligence")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    st.subheader("Dataset Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question")

    if st.button("Ask Rabbitt"):

        q = question.lower()

        if "highest revenue" in q and "region" in q:

            result = df.groupby("region")["revenue"].sum().reset_index()

            top = result.sort_values("revenue", ascending=False).iloc[0]

            st.success(f"Highest revenue region: {top['region']} ({top['revenue']})")

            fig = px.bar(result, x="region", y="revenue", title="Revenue by Region")

            st.plotly_chart(fig)

        elif "top customer" in q:

            result = df.groupby("customer")["revenue"].sum().reset_index()

            top = result.sort_values("revenue", ascending=False).iloc[0]

            st.success(f"Top customer: {top['customer']} ({top['revenue']})")

            fig = px.bar(result, x="customer", y="revenue", title="Revenue by Customer")

            st.plotly_chart(fig)

        elif "revenue by category" in q:

            result = df.groupby("category")["revenue"].sum().reset_index()

            fig = px.pie(result, names="category", values="revenue", title="Revenue by Category")

            st.plotly_chart(fig)

        else:

            st.warning("Try asking: Which region has the highest revenue?")