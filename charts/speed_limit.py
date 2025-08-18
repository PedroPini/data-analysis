import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_speed_limit(by_speed: pd.DataFrame):
    fig, ax = plt.subplots()
    ax.bar(by_speed["Speed Limit"].astype(str), by_speed["Crash ID"])
    ax.set_title("Fatalities by Speed Limit")
    ax.set_xlabel("Speed Limit (km/h)")
    ax.set_ylabel("Fatalities")
    st.pyplot(fig, clear_figure=True)