import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import plotly.express as px

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(layout="wide", page_title="Zomato Geo-Intelligence", page_icon="🗺️")

# --- 2. CUSTOM CSS (THE DESIGN UPGRADE) ---
st.markdown("""
<style>
    /* MAIN BACKGROUND */
    [data-testid="stAppViewContainer"] {
        background-color: #050505;
        background-image: radial-gradient(circle at 50% 50%, #1a1a2e 0%, #000000 100%);
    }
    
    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: #0a0a0f;
        border-right: 1px solid rgba(0, 229, 255, 0.2);
    }
    
    /* GRADIENT TITLES */
    h1 {
        background: -webkit-linear-gradient(45deg, #00E5FF, #2979FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Segoe UI', sans-serif;
        font-weight: bold;
        padding-bottom: 20px;
    }
    h2, h3 {
        color: #e0e0e0 !important;
    }
    
    /* KPI BOXES (NEON GLOW) */
    .stat-box {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
        border: 1px solid rgba(0, 229, 255, 0.3);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 0 15px rgba(0, 229, 255, 0.1);
        transition: transform 0.3s ease;
    }
    .stat-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 25px rgba(0, 229, 255, 0.3);
        border-color: #00E5FF;
    }
    .stat-number {
        font-size: 36px;
        font-weight: bold;
        color: #00E5FF;
        text-shadow: 0 0 10px rgba(0, 229, 255, 0.5);
    }
    .stat-label {
        color: #94a3b8;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* CUSTOM INFO BOX */
    .stAlert {
        background-color: rgba(41, 121, 255, 0.1);
        border: 1px solid #2979FF;
        color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. LOAD DATA ---
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("hyderabad_restaurants.csv")
        return df
    except FileNotFoundError:
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.error("⚠️ Data file not found. Please run 'python generate_data.py' first!")
    st.stop()

# --- 4. SIDEBAR CONTROLS ---
st.sidebar.title("🎛️ Market Controls")
st.sidebar.markdown("---")

all_areas = df['Area'].unique().tolist()
all_cuisines = df['Cuisine'].unique().tolist()

selected_area = st.sidebar.multiselect("📍 Select Area", all_areas, default=all_areas)
selected_cuisine = st.sidebar.multiselect("🥘 Select Cuisine", all_cuisines, default=all_cuisines)
min_rating = st.sidebar.slider("⭐ Minimum Rating", 0.0, 5.0, 3.5)

# Filter Data
filtered_df = df[
    (df['Area'].isin(selected_area)) & 
    (df['Cuisine'].isin(selected_cuisine)) & 
    (df['Rating'] >= min_rating)
]

# --- 5. DASHBOARD LAYOUT ---
st.title("Hyderabad Geo-Intelligence Hub")
st.markdown("##### 🚀 Analyze competitive zones and find optimal business locations.")

# Crash protection
if filtered_df.empty:
    st.warning("⚠️ No restaurants match your filters! Please adjust the sidebar controls.")
    st.stop()

# KPIs
avg_rating = round(filtered_df["Rating"].mean(), 1)
avg_cost = int(filtered_df["Cost for Two"].mean())
try:
    top_cuisine = filtered_df["Cuisine"].mode()[0]
except:
    top_cuisine = "N/A"

# Using HTML to render the Custom CSS Boxes
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{len(filtered_df)}</div><div class="stat-label">Restaurants</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{avg_rating}</div><div class="stat-label">Avg Rating</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="stat-box"><div class="stat-number">₹{avg_cost}</div><div class="stat-label">Avg Cost</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="stat-box"><div class="stat-number" style="font-size:24px; padding-top:10px;">{top_cuisine}</div><div class="stat-label">Top Trend</div></div>', unsafe_allow_html=True)

st.markdown("---")

# --- 6. MAP & CHARTS ---
c1, c2 = st.columns([2, 1])

with c1:
    st.markdown("### 🗺️ Live Market Map")
    # Dark Map Style
    m = folium.Map(location=[17.44, 78.38], zoom_start=12, tiles='CartoDB dark_matter')
    
    for i, row in filtered_df.iterrows():
        # Neon Colors for markers
        color = "#00E676" if row['Rating'] >= 4.0 else "#FF1744" if row['Rating'] < 3.5 else "#FFEA00"
        
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=8,
            popup=f"<b>{row['Restaurant Name']}</b><br>⭐ {row['Rating']}<br>💸 ₹{row['Cost for Two']}",
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.6,
            weight=1
        ).add_to(m)
        
    st_folium(m, width="100%", height=500)

with c2:
    st.markdown("### 📊 Market Mix")
    
    # Chart 1: Neon Bar
    fig_cuisine = px.bar(
        filtered_df['Cuisine'].value_counts().reset_index(),
        x='Cuisine', y='count',
        color='count',
        color_continuous_scale='Bluyl', # Blue-Yellow scale matches neon theme
        template='plotly_dark'
    )
    fig_cuisine.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_cuisine, use_container_width=True)
    
    # Chart 2: Scatter
    fig_scatter = px.scatter(
        filtered_df,
        x="Cost for Two", y="Rating",
        color="Area", size="Votes",
        template='plotly_dark'
    )
    fig_scatter.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_scatter, use_container_width=True)

# --- 7. AI RECOMMENDATION ---
st.markdown("### 🤖 AI Business Consultant")

if not filtered_df.empty:
    worst_area = filtered_df.groupby('Area')['Rating'].mean().idxmin()
    best_cuisine = filtered_df.groupby('Cuisine')['Votes'].mean().idxmax()
    
    st.info(f"""
    **💡 Strategic Insight:**
    
    If you plan to open a new restaurant, data suggests:
    1.  **Gap Analysis:** The area **{worst_area}** currently has lower quality ratings. Entering this market with high standards offers a competitive advantage.
    2.  **Consumer Preference:** The most engaged audience (highest votes) is currently seeking **{best_cuisine}**.
    """)