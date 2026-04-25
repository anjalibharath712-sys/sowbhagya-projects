import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Predictive TP Dashboard")

data = pd.read_csv('processed_data.csv')
st.dataframe(data)

fig, ax = plt.subplots()
ax.hist(data['target'])
st.pyplot(fig)