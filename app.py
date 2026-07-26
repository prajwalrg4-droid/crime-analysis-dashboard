import streamlit as st
import pandas as pd

st.title("Crime Analysis Dashboard")

st.write("Prototype submitted for Datathon 2026")

data = {
    "District": ["Bengaluru", "Mysuru", "Hubballi"],
    "Crime Count": [120, 90, 60]
}

df = pd.DataFrame(data)

st.dataframe(df)

st.bar_chart(df.set_index("District"))
