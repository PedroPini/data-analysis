import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_yearly_trend(by_year: pd.DataFrame):
    fig, ax = plt.subplots()
    ax.plot(by_year["Year"], by_year["Fatalities"], marker="o")
    ax.set_title("Yearly Road Fatalities")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Fatalities")
    ax.grid(True, alpha=0.3)
    st.pyplot(fig, clear_figure=True)