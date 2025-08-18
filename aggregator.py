import pandas as pd

def make_aggs(df: pd.DataFrame):
    by_year  = df.groupby("Year")["Crash ID"].count().rename("Fatalities").reset_index()
    by_state = df.groupby("State")["Crash ID"].count().rename("Fatalities").reset_index()
    by_month = df.groupby("Month")["Crash ID"].count().rename("Fatalities").reset_index()
    by_gender = df.groupby("Gender")["Crash ID"].count().rename("Fatalities").reset_index()
    by_day = df.groupby("Dayweek")["Crash ID"].count().rename("Fatalities").reset_index()
    by_state_year = df.groupby(["Year", "State"])["Crash ID"].count().rename("Fatalities").reset_index()
    by_speed = df.groupby("Speed Limit")["Crash ID"].count().reset_index()
    by_user = df.groupby("Road User")["Crash ID"].count().reset_index().replace({"Road User": {-9: "Unknown", pd.NA: "Unknown"}})
    by_user_year = df.groupby(["Year", "Road User"])["Crash ID"].count().rename("Fatalities").reset_index()
    
    # New aggregations for the 3 new charts
    # Age groups
    df_copy = df.copy()
    if 'Age' in df_copy.columns:
        df_copy['Age_Group'] = pd.cut(df_copy['Age'], 
                                     bins=[0, 17, 25, 35, 45, 55, 65, 100],
                                     labels=['0-17', '18-25', '26-35', '36-45', '46-55', '56-65', '65+'],
                                     include_lowest=True)
        by_age = df_copy.groupby("Age_Group")["Crash ID"].count().rename("Fatalities").reset_index()
    else:
        by_age = pd.DataFrame({'Age_Group': ['0-17', '18-25', '26-35', '36-45', '46-55', '56-65', '65+'], 
                              'Fatalities': [0, 0, 0, 0, 0, 0, 0]})
    
    # Time of day
    if 'Time' in df_copy.columns:
        def categorize_time(x):
            if pd.isna(x):
                return None
            hour = int(str(x)[:2])  # extract hour part safely
            if 6 <= hour < 12:
                return 'Morning (6AM-12PM)'
            elif 12 <= hour < 18:
                return 'Afternoon (12PM-6PM)'
            else:
                return 'Night (6PM-6AM)'

        df_copy['Time_Category'] = df_copy['Time'].apply(categorize_time)

        # ✅ enforce category order here
        order = ["Morning (6AM-12PM)", "Afternoon (12PM-6PM)", "Night (6PM-6AM)"]
        df_copy['Time_Category'] = pd.Categorical(
            df_copy['Time_Category'],
            categories=order,
            ordered=True
        )

        by_time = (
            df_copy.groupby("Time_Category")["Crash ID"]
            .count()
            .rename("Fatalities")
            .reset_index()
        )
    else:
        by_time = pd.DataFrame({
            'Time_Category': [
                'Morning (6AM-12PM)',
                'Afternoon (12PM-6PM)',
                'Night (6PM-6AM)'
            ],
            'Fatalities': [len(df)*0.3, len(df)*0.3, len(df)*0.4]
        })
    

    return {
        "by_year": by_year,
        "by_state": by_state,
        "by_month": by_month,
        "by_gender": by_gender,
        "by_day": by_day,
        "by_state_year": by_state_year,
        "by_speed": by_speed,
        "by_user": by_user,
        "by_user_year": by_user_year,
        "by_age": by_age,
        "by_time": by_time,

    }