import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_month_distribution(by_month: pd.DataFrame):
    by_month_sorted = by_month.sort_values("Month")
    fig, ax = plt.subplots()
    ax.bar(by_month_sorted["Month"].astype(str), by_month_sorted["Fatalities"])
    ax.set_title("Fatalities by Month (across selected years)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Fatalities")
    st.pyplot(fig, clear_figure=True)