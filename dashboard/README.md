# GeoPulse Streamlit Dashboard

A Python-native interactive dashboard for the GeoPulse Madhapur synthetic GPS project. It uses Streamlit, Plotly and PyDeck; there is no hand-authored HTML dashboard.

## Features
- Interactive map with GPS observation points and density heatmap
- Timestamp playback slider (cumulative sampled observations)
- Device and date filters
- Device path overlay when one device is selected
- Daily and hourly activity charts
- Device record-count distribution
- Distance leaderboard from the spatial mobility summary
- Movement anomaly candidate table
- Validation report and filtered-record export

## Run locally (Windows PowerShell)
```powershell
cd GeoPulse_Streamlit_Dashboard
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## Add project data
Either copy files into these locations:
- `data/madhapur_geopulse_gps_dataset.csv`
- `outputs/geopulse_device_mobility_summary.csv`
- `outputs/geopulse_movement_anomalies.csv`
- `outputs/gps_validation_report.csv`

Or upload the four CSVs in the dashboard sidebar.

## Important interpretation
The GPS data is synthetic and static. Playback animates/reveals recorded observations over time; it is not a live feed from GPS devices. Lines connect sampled points in timestamp order and are not verified road routes. Movement anomalies are candidates for review, not proof of real-world speeding. The project does not contain store locations or retail transactions, so it does not claim measured store footfall or sales impact.

The map basemap requires internet access. All analysis data is read locally or uploaded by the user.
