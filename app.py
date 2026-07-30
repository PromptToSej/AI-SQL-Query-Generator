import streamlit as st
import pandas as pd
from database import get_connection
from sql_generator import generate_sql

st.set_page_config(page_title="AI SQL Query Generator")

st.title("🤖 AI SQL Query Generator")

query = st.text_input(
    "Enter Question",
    placeholder="Show employees earning more than 50000"
)

if st.button("Generate SQL"):

    sql = generate_sql(query)

    st.subheader("Generated SQL")
    st.code(sql, language="sql")

    try:
        conn = get_connection()

        df = pd.read_sql(sql, conn)

        st.subheader("Result")
        st.dataframe(df)

        conn.close()

    except Exception as e:
        st.error(e)