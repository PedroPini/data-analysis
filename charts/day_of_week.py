import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_day_of_week(by_day: pd.DataFrame):
    by_day_sorted = by_day.sort_values("Fatalities", ascending=False)
    fig, ax = plt.subplots()
    ax.bar(by_day_sorted["Dayweek"].astype(str), by_day_sorted["Fatalities"], width=0.50)
    ax.margins(x=0.02) 
    ax.set_title("Fatalities by Day of Week")

    ax.set_ylabel("Fatalities")
    st.pyplot(fig, clear_figure=True)