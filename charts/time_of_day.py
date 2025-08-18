import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_time_of_day(by_time: pd.DataFrame):
    """Plot fatalities by time of day with morning, afternoon, and night split"""
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Define colors for each category (same order as your df)
    colors = ['#1f77b4', '#FFA500', '#FF6347']  
    # blue for morning, orange for afternoon, red for night
    
    bars = ax.bar(by_time["Time_Category"], by_time["Fatalities"], 
                  color=colors[:len(by_time)])  # handles 2 or 3 groups
    
    ax.set_title("Fatalities by Time of Day", fontsize=14, fontweight='bold')
    ax.set_xlabel("Time Period")
    ax.set_ylabel("Number of Fatalities")
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{int(height)}', ha='center', va='bottom')
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig, clear_figure=True)