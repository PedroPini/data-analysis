import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import matplotlib.ticker as mtick
from matplotlib.ticker import MaxNLocator

def plot_road_user(by_user_year: pd.DataFrame):
    # Create pivot table for better visualization
    pivot_df = by_user_year.pivot(index='Year', columns='Road User', values='Fatalities').fillna(0)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Plot lines for each road user type
    for road_user in pivot_df.columns:
        ax.plot(pivot_df.index, pivot_df[road_user], marker='o', linewidth=2, label=road_user)
    
    ax.set_title("Fatalities by Road User Type Over Time")
    ax.set_xlabel("Year")
    ax.set_ylabel("Fatalities")
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    
    # Format y-axis to show integers
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{int(x):,}"))
    
    plt.tight_layout()
    st.pyplot(fig)