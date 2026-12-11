# GeoPulse — Hyper-Local Retail Mobility Analytics

## Project Overview
GeoPulse analyzes synthetic GPS observations in Madhapur, Hyderabad.

## Technology Stack
- Python, Pandas, NumPy
- SQL, PostgreSQL, PostGIS foundation
- Streamlit, Plotly, PyDeck
- Git and GitHub

## Dataset
- 5,000 GPS observations
- 250 devices
- 20 observations per device
- 1–7 November 2026

## Dashboard Features
- Interactive GPS map and heatmap
- Device and date filters
- Timestamp playback
- Daily and hourly charts
- Distance leaderboard
- Movement anomaly candidates
- Data quality report
- CSV export

## Run Dashboard
python -m venv .venv
python -m pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/app.py

## Limitations
- Synthetic GPS data, not live tracking.
- Paths are not verified road routes.
- Anomalies are candidates, not confirmed violations.
- No actual retail transactions or store-footfall data.
- PostGIS execution requires verification.

## Contributors
- Aswin Raja K.
- Poojitha
- Prasuna
- Srivaishnavi
