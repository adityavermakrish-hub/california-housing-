
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="California Housing Dashboard", layout="wide")

# =============================
# LOAD DATA
# =============================
@st.cache_data
def load_data():
    df = pd.read_csv("housing.csv")   # Make sure your dataset file is named housing.csv
    return df

df = load_data()

# =============================
# SIDEBAR FILTERS
# =============================
st.sidebar.header("🔎 Filters")

income_range = st.sidebar.slider(
    "Median Income Range",
    float(df.MedInc.min()),
    float(df.MedInc.max()),
    (float(df.MedInc.min()), float(df.MedInc.max()))
)

age_range = st.sidebar.slider(
    "House Age Range",
    int(df.HouseAge.min()),
    int(df.HouseAge.max()),
    (int(df.HouseAge.min()), int(df.HouseAge.max()))
)

rooms_range = st.sidebar.slider(
    "Average Rooms Range",
    float(df.AveRooms.min()),
    float(df.AveRooms.max()),
    (float(df.AveRooms.min()), float(df.AveRooms.max()))
)

population_range = st.sidebar.slider(
    "Population Range",
    int(df.Population.min()),
    int(df.Population.max()),
    (int(df.Population.min()), int(df.Population.max()))
)

# Apply filters
filtered_df = df[
    (df.MedInc.between(*income_range)) &
    (df.HouseAge.between(*age_range)) &
    (df.AveRooms.between(*rooms_range)) &
    (df.Population.between(*population_range))
]

# =============================
# TITLE
# =============================
st.title("🏡 California Housing Analytics Dashboard")

# =============================
# KPI SECTION
# =============================
col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg House Value ($)", f"{filtered_df.MedHouseValue.mean()*100000:,.0f}")
col2.metric("Avg Median Income", f"{filtered_df.MedInc.mean():.2f}")
col3.metric("Avg Population", f"{filtered_df.Population.mean():,.0f}")
col4.metric("Avg Rooms", f"{filtered_df.AveRooms.mean():.2f}")

st.markdown("---")

# =============================
# PRICE DISTRIBUTION
# =============================
fig_hist = px.histogram(
    filtered_df,
    x="MedHouseValue",
    nbins=50,
    title="Distribution of Median House Value"
)
st.plotly_chart(fig_hist, use_container_width=True)

# =============================
# SCATTER PLOTS
# =============================
col1, col2 = st.columns(2)

fig1 = px.scatter(
    filtered_df,
    x="MedInc",
    y="MedHouseValue",
    title="Income vs House Value",
    trendline="ols"
)
col1.plotly_chart(fig1, use_container_width=True)

fig2 = px.scatter(
    filtered_df,
    x="HouseAge",
    y="MedHouseValue",
    title="House Age vs House Value"
)
col2.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

fig3 = px.scatter(
    filtered_df,
    x="AveRooms",
    y="MedHouseValue",
    title="Rooms vs House Value"
)
col3.plotly_chart(fig3, use_container_width=True)

fig4 = px.scatter(
    filtered_df,
    x="Population",
    y="MedHouseValue",
    title="Population vs House Value"
)
col4.plotly_chart(fig4, use_container_width=True)

# =============================
# MAP VISUALIZATION
# =============================
st.markdown("### 🗺 Geographic Distribution")

fig_map = px.scatter_mapbox(
    filtered_df,
    lat="Latitude",
    lon="Longitude",
    color="MedHouseValue",
    size="Population",
    mapbox_style="carto-positron",
    zoom=5,
    title="California Housing Price Map"
)

st.plotly_chart(fig_map, use_container_width=True)

# =============================
# CORRELATION HEATMAP
# =============================
st.markdown("### 🔥 Correlation Heatmap")

corr = filtered_df.corr()

fig, ax = plt.subplots()
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig)

st.markdown("---")
st.dataframe(filtered_df.head())
