import streamlit as st
import pandas as pd

FILE_PATH = "./files/bitre_fatalities_jul2025 (2).xlsx"

@st.cache_data
def load_data(path: str):
    df_fatality = pd.read_excel(path, sheet_name="BITRE_Fatality", skiprows=4)
    df_count_by_date = pd.read_excel(path, sheet_name="BITRE_Count_By_Date", skiprows=3)
    return df_fatality, df_count_by_date