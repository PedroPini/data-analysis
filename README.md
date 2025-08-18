# BITRE Road Fatalities Explorer

A comprehensive Streamlit dashboard for analyzing Australian road fatality data from the Bureau of Infrastructure and Transport Research Economics (BITRE).

### URL: https://data-analysis-mbxmpsrvvn7vdoesfonymu.streamlit.app/

## Overview

This interactive web application provides detailed analysis and visualization of road fatality statistics across Australia. Users can filter data by year, state, and gender, then explore various trends and patterns through multiple chart types and export capabilities.

## Features

### Interactive Filtering
- **Year Range**: Filter data from any starting year to present
- **State Selection**: Multi-select filter for Australian states and territories
- **Gender Filter**: Filter by gender demographics

### Comprehensive Analytics
- **Yearly Trends**: Track fatality counts over time
- **State Comparisons**: Compare fatalities across states and over time
- **Temporal Patterns**: Monthly, daily, and time-of-day distributions
- **Demographics**: Gender and age group breakdowns
- **Road Context**: Speed limit and road user type analysis

### Data Export Options
- **CSV Export**: Filtered raw data and count summaries
- **Excel Export**: Multi-sheet workbook with all aggregated data
- **Real-time Updates**: All exports reflect current filter selections

## Installation

1. Clone the repository:
```bash
git clone [<repository-url>](https://github.com/PedroPini/data-analysis.git)
cd data-analysis
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install streamlit pandas matplotlib xlsxwriter openpyxl
or
pip install -r requirements.txt
```

## Usage

1. Ensure your BITRE fatality data file is placed in the `files/` directory
2. Run the Streamlit application:
```bash
streamlit run app.py
```
3. Open your browser to the provided local URL (typically `http://localhost:8501`)

## Data Requirements

The application expects an Excel file with the following structure:
- **Sheet 1**: "BITRE_Fatality" (starting from row 5)
- **Sheet 2**: "BITRE_Count_By_Date" (starting from row 4)

Required columns in the fatality data:
- `Crash ID`, `Year`, `State`, `Gender`, `Month`, `Dayweek`
- `Speed Limit`, `Road User`, `Age`, `Time`

## Project Structure

```
├── app.py                 # Main Streamlit application
├── data.py               # Data loading and caching
├── ui_filters.py         # Sidebar filtering logic
├── aggregator.py         # Data aggregation functions
├── charts/               # Visualization modules
│   ├── yearly_trend.py
│   ├── state_over_time.py
│   ├── month_distribution.py
│   ├── day_of_week.py
│   ├── gender_distribution.py
│   ├── speed_limit.py
│   ├── road_user.py
│   ├── age_distribution.py
│   └── time_of_day.py
├── utils/
│   └── export.py         # Excel export utilities
└── files/                # Data files directory
```

## Key Metrics Displayed

- **Total Fatalities**: Count of unique crash incidents
- **Geographic Coverage**: Number of states/territories selected
- **Demographic Coverage**: Number of gender categories included
- **Temporal Coverage**: Number of years in the dataset

## Chart Types

1. **Yearly Trend**: Line chart showing fatality counts over time
2. **State Over Time**: Multi-line comparison across states
3. **Monthly Distribution**: Seasonal patterns in fatalities
4. **Day of Week**: Weekly patterns in road incidents
5. **Gender Distribution**: Demographic breakdown
6. **Speed Limit Analysis**: Fatalities by speed limit zones
7. **Road User Breakdown**: Analysis by user type (driver, passenger, pedestrian, etc.)
8. **Age Distribution**: Fatalities across age groups
9. **Time of Day**: Day vs. night incident patterns

## Technical Details

- **Framework**: Streamlit for web interface
- **Data Processing**: Pandas for data manipulation
- **Visualization**: Matplotlib for chart generation
- **Export**: XlsxWriter for Excel file generation
- **Caching**: Streamlit's built-in caching for performance

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add appropriate tests
5. Submit a pull request

## Data Source

This application is designed to work with road fatality data from the Bureau of Infrastructure and Transport Research Economics (BITRE), Australian Government Department of Infrastructure, Transport, Regional Development, Communications and the Arts.
