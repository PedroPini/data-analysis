import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_state_over_time(by_state_year: pd.DataFrame):
    pivot = (by_state_year.pivot(index="Year", columns="State", values="Fatalities")
             .fillna(0).astype(int))
    fig, ax = plt.subplots()
    pivot.plot(ax=ax)  # multiple lines
    ax.set_title("Fatalities by State over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Fatalities")
    ax.grid(True, alpha=0.3)
    st.pyplot(fig, clear_figure=True)