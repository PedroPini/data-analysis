import streamlit as st
import pandas as pd

def sidebar_filters(df_fatality_raw: pd.DataFrame):
    st.sidebar.header("Filters")
    min_year = int(df_fatality_raw["Year"].min())
    max_year = int(df_fatality_raw["Year"].max())
    from_year = st.sidebar.slider("From Year (inclusive)", min_value=min_year, max_value=max_year, value=2020, step=1)

    states = sorted(df_fatality_raw["State"].dropna().unique().tolist())
    state_filter = st.sidebar.multiselect("States", options=states, default=states)

    genders = sorted(df_fatality_raw["Gender"].dropna().unique().tolist())
    gender_filter = st.sidebar.multiselect("Gender", options=genders, default=genders)

    df = df_fatality_raw.copy()
    df = df[df["Year"] >= from_year]
    if state_filter:
        df = df[df["State"].isin(state_filter)]
    if gender_filter:
        df = df[df["Gender"].isin(gender_filter)]

    return df, from_year, max_year, state_filter, gender_filter