from pathlib import Path
import io
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pydeck as pdk

st.set_page_config(page_title="GeoPulse | Mobility Intelligence", page_icon="📍", layout="wide", initial_sidebar_state="expanded")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(145deg,#08111f 0%,#0b1727 55%,#101d30 100%);color:#edf4ff;}
[data-testid="stSidebar"] {background:#0d1a2b;border-right:1px solid #263951;}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif;letter-spacing:-.4px}
h1 {font-size:2rem!important}
[data-testid="stMetric"] {background:linear-gradient(145deg,#13243a,#101d30);border:1px solid #29415c;padding:15px 17px;border-radius:15px}
[data-testid="stMetricLabel"] {color:#9db1c8!important}
[data-testid="stMetricValue"] {color:#54d9e6!important}
.block-container {padding-top:1.5rem;padding-bottom:2.5rem;max-width:1600px}
section[data-testid="stSidebar"] .stRadio label {color:#dce9f8}
div[data-testid="stAlert"] {border-radius:12px}
.small-muted {color:#94a9c0;font-size:.82rem}
.pill {display:inline-block;padding:5px 10px;border:1px solid #285c58;border-radius:20px;background:#102b2b;color:#69dfb2;font-size:.75rem}
.panel-title {font-family:'Space Grotesk';font-size:1.02rem;font-weight:600;margin:0 0 .55rem 0}
hr {border-color:#263951}
</style>
""", unsafe_allow_html=True)

BASE = Path(__file__).resolve().parent.parent

def read_csv_upload(upload, fallback):
    if upload is not None:
        return pd.read_csv(upload)
    if fallback.exists():
        return pd.read_csv(fallback)
    return None

def clean_gps(df):
    if df is None: return None
    required = {"DeviceID","Latitude","Longitude","Timestamp"}
    if not required.issubset(df.columns):
        st.error("GPS CSV must contain DeviceID, Latitude, Longitude and Timestamp.")
        return None
    out = df.copy()
    out["Latitude"] = pd.to_numeric(out["Latitude"], errors="coerce")
    out["Longitude"] = pd.to_numeric(out["Longitude"], errors="coerce")
    out["Timestamp"] = pd.to_datetime(out["Timestamp"], errors="coerce")
    out["DeviceID"] = out["DeviceID"].astype(str).str.strip()
    out = out.dropna(subset=["DeviceID","Latitude","Longitude","Timestamp"])
    out = out[(out.Latitude.between(-90,90)) & (out.Longitude.between(-180,180))]
    out["Date"] = out["Timestamp"].dt.date.astype(str)
    out["Hour"] = out["Timestamp"].dt.hour
    return out.sort_values("Timestamp")

def style_fig(fig, height=320):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#dce8f6",family="DM Sans"), margin=dict(l=8,r=8,t=35,b=8),
        legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(color="#b8c9dc")),
        xaxis=dict(gridcolor="#24364c",zerolinecolor="#24364c"),
        yaxis=dict(gridcolor="#24364c",zerolinecolor="#24364c")
    )
    return fig

st.sidebar.markdown("## 📍 GeoPulse")
st.sidebar.caption("HYPER-LOCAL MOBILITY INTELLIGENCE")
st.sidebar.markdown("---")
st.sidebar.markdown("### Data sources")
gps_upload = st.sidebar.file_uploader("GPS dataset (.csv)", type="csv", key="gps")
mob_upload = st.sidebar.file_uploader("Device mobility summary (.csv)", type="csv", key="mob")
anom_upload = st.sidebar.file_uploader("Movement anomaly candidates (.csv)", type="csv", key="anom")
val_upload = st.sidebar.file_uploader("GPS validation report (.csv)", type="csv", key="val")

gps_raw = read_csv_upload(gps_upload, BASE/"data"/"madhapur_geopulse_gps_dataset.csv")
mob = read_csv_upload(mob_upload, BASE/"outputs"/"postgis"/"geopulse_device_mobility_summary.csv")
anom = read_csv_upload(anom_upload, BASE/"outputs"/"postgis"/"geopulse_movement_anomalies.csv")
validation = read_csv_upload(val_upload, BASE/"outputs"/"gps_validation_report.csv")
gps = clean_gps(gps_raw)

st.markdown("# GeoPulse <span style='color:#4bd7e5'>/</span> Mobility Intelligence", unsafe_allow_html=True)
st.markdown("<span class='small-muted'>Madhapur, Hyderabad · Synthetic GPS observation analytics · Project dashboard</span>", unsafe_allow_html=True)
st.markdown("<span class='pill'>● ANALYTICS WORKSPACE</span>", unsafe_allow_html=True)

if gps is None or gps.empty:
    st.warning("Upload the GPS dataset from the sidebar, or place it at `data/madhapur_geopulse_gps_dataset.csv` beside app.py.")
    st.stop()

# validate optional sources without fabricating metrics
mob = mob if mob is not None else pd.DataFrame()
anom = anom if anom is not None else pd.DataFrame()
validation = validation if validation is not None else pd.DataFrame()

# Filters
with st.sidebar:
    st.markdown("---")
    st.markdown("### Explore")
    devices = sorted(gps.DeviceID.unique().tolist())
    selected_devices = st.multiselect("Devices", devices, default=[])
    dates = sorted(gps.Date.unique().tolist())
    selected_dates = st.multiselect("Observation dates", dates, default=[])
    map_mode = st.radio("Map layer", ["Movement points","Density heatmap"], horizontal=False)
    st.markdown("---")
    st.markdown("### Playback")
    playback = st.checkbox("Enable timestamp playback", value=False)
    if playback:
        all_times = sorted(gps.Timestamp.unique())
        if len(all_times)>1:
            idx = st.slider("Playback time",0,len(all_times)-1,0)
            current_time = all_times[idx]
        else:
            current_time = all_times[0]
    else:
        current_time = None

f = gps.copy()
if selected_devices: f = f[f.DeviceID.isin(selected_devices)]
if selected_dates: f = f[f.Date.isin(selected_dates)]
if playback and current_time is not None: f = f[f.Timestamp <= pd.Timestamp(current_time)]
if f.empty:
    st.info("No observations match the selected filters.")
    st.stop()

device_count = f.DeviceID.nunique()
row_count = len(f)
mob_filtered = mob.copy()
if not mob_filtered.empty and "device_id" in mob_filtered.columns and selected_devices:
    mob_filtered = mob_filtered[mob_filtered.device_id.isin(selected_devices)]
avg_distance = None
flagged = None
if not mob_filtered.empty and "total_distance_m" in mob_filtered.columns:
    avg_distance = pd.to_numeric(mob_filtered.total_distance_m,errors="coerce").mean()/1000
if not mob_filtered.empty and "flagged_movements" in mob_filtered.columns:
    flagged = pd.to_numeric(mob_filtered.flagged_movements,errors="coerce").sum()
val_status = "Not loaded"
if not validation.empty and {"Metric","Value"}.issubset(validation.columns):
    match = validation.loc[validation.Metric.astype(str).str.lower()=="overall validation","Value"]
    if len(match): val_status = str(match.iloc[0])

m1,m2,m3,m4,m5 = st.columns(5)
m1.metric("GPS observations",f"{row_count:,}")
m2.metric("Active devices",f"{device_count:,}")
m3.metric("Avg distance / device",f"{avg_distance:.2f} km" if avg_distance is not None and pd.notna(avg_distance) else "—")
m4.metric("Flagged movements",f"{int(flagged):,}" if flagged is not None and pd.notna(flagged) else "—")
m5.metric("Validation",val_status)

st.markdown("---")
left,right = st.columns([1.7,1],gap="large")
with left:
    st.markdown("<div class='panel-title'>🗺️ Spatial movement explorer</div>",unsafe_allow_html=True)
    st.caption("Points show sampled GPS observations. Playback reveals cumulative observations up to the selected timestamp.")
    layer_data = f.copy()
    layer_data["radius"] = 45 if len(layer_data)<1000 else 28
    layer_data["color_r"] = 68
    layer_data["color_g"] = 215
    layer_data["color_b"] = 230
    if map_mode == "Density heatmap":
        layer = pdk.Layer("HeatmapLayer",data=layer_data,get_position='[Longitude, Latitude]',get_weight=1,radiusPixels=35,intensity=1,threshold=0.05)
    else:
        layer = pdk.Layer("ScatterplotLayer",data=layer_data,get_position='[Longitude, Latitude]',get_radius='radius',get_fill_color='[color_r,color_g,color_b,170]',get_line_color=[235,245,255,100],line_width_min_pixels=1,pickable=True,opacity=.78)
    layers=[layer]
    if selected_devices and len(selected_devices)==1:
        route = f[f.DeviceID==selected_devices[0]].sort_values("Timestamp")
        if len(route)>1:
            path_data=pd.DataFrame([{"path":[[r.Longitude,r.Latitude] for _,r in route.iterrows()],"name":selected_devices[0]}])
            layers.append(pdk.Layer("PathLayer",data=path_data,get_path="path",get_color=[255,174,91,220],width_min_pixels=3,pickable=True))
    view=pdk.ViewState(latitude=float(f.Latitude.mean()),longitude=float(f.Longitude.mean()),zoom=14.4,pitch=35,bearing=0)
    deck=pdk.Deck(layers=layers,initial_view_state=view,tooltip={"text":"Device: {DeviceID}\\nTime: {Timestamp}\\nLat: {Latitude}\\nLon: {Longitude}"},map_style="https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json")
    st.pydeck_chart(deck,width="stretch",height=510)
    st.caption("Map tiles require internet. Movement paths connect observations in timestamp order; they are not verified road routes.")
with right:
    st.markdown("<div class='panel-title'>📈 Activity over time</div>",unsafe_allow_html=True)
    daily=f.groupby("Date").size().reset_index(name="Observations")
    fig=px.bar(daily,x="Date",y="Observations",color_discrete_sequence=["#45d5e4"])
    st.plotly_chart(style_fig(fig,250),width="stretch")
    st.markdown("<div class='panel-title'>🕒 Observation pattern by hour</div>",unsafe_allow_html=True)
    hourly=f.groupby("Hour").size().reindex(range(24),fill_value=0).reset_index(name="Observations")
    fig=px.area(hourly,x="Hour",y="Observations",markers=True,color_discrete_sequence=["#7b9fff"])
    fig.update_traces(line=dict(width=2),fillcolor="rgba(113,156,255,.18)")
    st.plotly_chart(style_fig(fig,235),width="stretch")

st.markdown("---")
c1,c2=st.columns(2,gap="large")
with c1:
    st.markdown("<div class='panel-title'>🚶 Device activity distribution</div>",unsafe_allow_html=True)
    per_device=f.groupby("DeviceID").size().reset_index(name="Records")
    bins=pd.cut(per_device.Records,bins=[0,5,10,15,20,100000],labels=["1–5","6–10","11–15","16–20",">20"])
    dist=bins.value_counts(sort=False).reset_index();dist.columns=["Record band","Devices"]
    fig=px.bar(dist,x="Record band",y="Devices",color_discrete_sequence=["#48d7c1"])
    st.plotly_chart(style_fig(fig,300),width="stretch")
with c2:
    st.markdown("<div class='panel-title'>📍 Observation footprint</div>",unsafe_allow_html=True)
    fig=px.scatter(f,x="Longitude",y="Latitude",color="Date",hover_data=["DeviceID","Timestamp"],opacity=.55)
    fig.update_traces(marker=dict(size=5))
    st.plotly_chart(style_fig(fig,300),width="stretch")

st.markdown("---")
st.markdown("## Mobility analysis")
a1,a2=st.columns([1.1,1],gap="large")
with a1:
    st.markdown("<div class='panel-title'>🏁 Device distance leaderboard</div>",unsafe_allow_html=True)
    if not mob.empty and {"device_id","total_distance_m"}.issubset(mob.columns):
        mf=mob.copy()
        if selected_devices: mf=mf[mf.device_id.isin(selected_devices)]
        mf["distance_km"]=pd.to_numeric(mf.total_distance_m,errors="coerce")/1000
        top=mf.sort_values("distance_km",ascending=False).head(15)
        fig=px.bar(top.sort_values("distance_km"),x="distance_km",y="device_id",orientation="h",color="distance_km",color_continuous_scale=["#246b83","#49d8e5"])
        st.plotly_chart(style_fig(fig,390),width="stretch")
    else: st.info("Upload geopulse_device_mobility_summary.csv to enable distance analysis.")
with a2:
    st.markdown("<div class='panel-title'>⚠️ Movement anomaly candidates</div>",unsafe_allow_html=True)
    if not anom.empty:
        af=anom.copy()
        if selected_devices and "device_id" in af.columns: af=af[af.device_id.isin(selected_devices)]
        if "speed_kmh" in af: af["speed_kmh"]=pd.to_numeric(af.speed_kmh,errors="coerce")
        if "distance_m" in af: af["distance_m"]=pd.to_numeric(af.distance_m,errors="coerce")
        cols=[c for c in ["device_id","previous_time","recorded_at","distance_m","elapsed_seconds","speed_kmh"] if c in af.columns]
        st.dataframe(af.sort_values("speed_kmh",ascending=False) if "speed_kmh" in af else af, width="stretch",height=350,hide_index=True)
    else: st.info("Upload geopulse_movement_anomalies.csv to enable candidate anomaly review.")

st.markdown("---")
q1,q2=st.columns([1,1],gap="large")
with q1:
    st.markdown("<div class='panel-title'>🧪 Data quality report</div>",unsafe_allow_html=True)
    if not validation.empty and {"Metric","Value"}.issubset(validation.columns):
        st.dataframe(validation,width="stretch",hide_index=True,height=330)
    else: st.info("Upload gps_validation_report.csv to show validation results.")
with q2:
    st.markdown("<div class='panel-title'>🔎 Filtered observation records</div>",unsafe_allow_html=True)
    st.dataframe(f[["DeviceID","Latitude","Longitude","Timestamp"]].tail(300),width="stretch",height=330,hide_index=True)
    csv=f[["DeviceID","Latitude","Longitude","Timestamp"]].to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Download filtered GPS rows",csv,"geopulse_filtered_observations.csv","text/csv")

st.markdown("---")
st.caption("GeoPulse · Hyper-local retail mobility analytics · Synthetic GPS dataset. Anomaly flags are candidates for investigation, not proof of unsafe or illegal driving. No actual retail transaction, store-footfall, customer identity or real-time device feed is represented.")



