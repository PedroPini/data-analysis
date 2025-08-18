import streamlit as st
import pandas as pd

from data import load_data, FILE_PATH
from ui_filters import sidebar_filters
from aggregator import make_aggs
from utils.export import to_excel_bytes

# charts
from charts.yearly_trend import plot_yearly_trend
from charts.state_over_time import plot_state_over_time
from charts.month_distribution import plot_month_distribution
from charts.day_of_week import plot_day_of_week
from charts.gender_distribution import plot_gender_distribution
from charts.speed_limit import plot_speed_limit
from charts.road_user import plot_road_user
from charts.age_distribution import plot_age_distribution
from charts.time_of_day import plot_time_of_day


st.set_page_config(page_title="BITRE Road Fatalities — Explorer", layout="wide")
st.title("BITRE Road Fatalities — Explorer")

# --- DATA ---
df_fatality_raw, df_count_by_date = load_data(FILE_PATH)

# --- FILTERS (Sidebar) ---
df, from_year, max_year, state_filter, gender_filter = sidebar_filters(df_fatality_raw)

st.caption(f"Showing {len(df):,} records from {from_year}–{max_year}")

# --- METRICS ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Fatalities", f"{df['Crash ID'].nunique():,}")
c2.metric("States Selected", f"{len(state_filter)}")
c3.metric("Genders Selected", f"{len(gender_filter)}")
c4.metric("Years Covered", f"{df['Year'].nunique()}")

# --- RAW DATA ---
with st.expander("Raw Data (filtered by left panel)"):
    st.dataframe(df, use_container_width=True)

# --- AGGREGATIONS (for charts & exports) ---
aggs = make_aggs(df)

# --- CHARTS ---
st.subheader("Trends & Breakdown")
with st.expander("Yearly Road Fatalities"):
    plot_yearly_trend(aggs["by_year"])

with st.expander("Fatalities by State over Time"):
    plot_state_over_time(aggs["by_state_year"])

with st.expander("Fatalities by Month"):
    plot_month_distribution(aggs["by_month"])

with st.expander("Fatalities by Day of the Week"):
    plot_day_of_week(aggs["by_day"])

with st.expander("Fatalities by Gender"):
    plot_gender_distribution(aggs["by_gender"])

with st.expander("Fatalities by Speed Limit"):
    plot_speed_limit(aggs["by_speed"])

with st.expander("Fatalities by Road User"):
    plot_road_user(aggs["by_user_year"])

with st.expander("Fatalities by Age group"):
    plot_age_distribution(aggs["by_age"])

with st.expander("Fatalities by Time of Day"):
    plot_time_of_day(aggs["by_time"])



# --- EXPORTS ---
st.subheader("Export Data")
c1, c2 = st.columns(2)
c1.download_button(
    "Download filtered rows (CSV)",
    df.to_csv(index=False).encode("utf-8"),
    file_name=f"fatalities_filtered_from_{from_year}.csv",
    mime="text/csv",
)
c2.download_button(
    "Download counts by date (CSV)",
    df_count_by_date.to_csv(index=False).encode("utf-8"),
    file_name="counts_by_date.csv",
    mime="text/csv",
)

excel_bytes = to_excel_bytes({
    "Fatality_Filtered": df,
    "Count_By_Date": df_count_by_date,
    "By_Year": aggs["by_year"],
    "By_State": aggs["by_state"],
    "By_State_Year": aggs["by_state_year"],
    "By_Month": aggs["by_month"],
    "By_Gender": aggs["by_gender"],
    "By_DayOfWeek": aggs["by_day"],
    "By_RoadUser_Year": aggs["by_user_year"],
})
st.download_button(
    "Download ALL (Excel, multi-sheet)",
    data=excel_bytes,
    file_name=f"bitre_exports_from_{from_year}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)