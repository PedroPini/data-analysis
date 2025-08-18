import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

def plot_age_distribution(by_age: pd.DataFrame):
    """Plot fatalities by age group for demographic analysis"""
    # Sort by age group order
    age_order = ['0-17', '18-25', '26-35', '36-45', '46-55', '56-65', '65+']
    by_age['Age_Group'] = pd.Categorical(by_age['Age_Group'], categories=age_order, ordered=True)
    by_age_sorted = by_age.sort_values('Age_Group')
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Use a gradient color scheme
    colors = plt.cm.viridis(range(len(by_age_sorted)))
    bars = ax.bar(by_age_sorted["Age_Group"].astype(str), by_age_sorted["Fatalities"], color=colors)
    
    ax.set_title("Fatalities by Age Group", fontsize=14, fontweight='bold')
    ax.set_xlabel("Age Group")
    ax.set_ylabel("Number of Fatalities")
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                f'{int(height)}', ha='center', va='bottom')
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig, clear_figure=True)