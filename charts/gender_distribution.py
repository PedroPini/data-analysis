import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_gender_distribution(by_gender: pd.DataFrame):
    fig, ax = plt.subplots()
    ax.bar(by_gender["Gender"].astype(str), by_gender["Fatalities"])
    ax.set_title("Fatalities by Gender")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Fatalities")
    st.pyplot(fig, clear_figure=True)