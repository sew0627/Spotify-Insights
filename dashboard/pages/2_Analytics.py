import streamlit as st
import pandas as pd
from utils.database import load_tracks
from components.styles import load_css
import plotly.express as px

st.set_page_config(page_title="Analytics | HarmonyIQ", layout="wide")
load_css()
df = load_tracks()

st.sidebar.markdown('<h2><span class="spotify-green">Harmony</span>IQ</h2>', unsafe_allow_html=True)
genre = st.sidebar.selectbox("Filter by Genre", ["All"] + sorted(df["track_genre"].dropna().unique()))

if genre != "All":
    filtered_df = df[df["track_genre"] == genre]
else:
    filtered_df = df

st.markdown('<h1>Music Analytics</h1>', unsafe_allow_html=True)
st.markdown("<p style='color: #B3B3B3;'>Deep dive into audio characteristics and popularity drivers.</p><br/>", unsafe_allow_html=True)

# KPI SECTION
col1,col2,col3,col4 = st.columns(4)
with col1: st.metric("Avg Popularity", round(filtered_df["popularity"].mean(), 2))
with col2: st.metric("Avg Energy", round(filtered_df["energy"].mean(), 2))
with col3: st.metric("Avg Danceability", round(filtered_df["danceability"].mean(), 2))
with col4: st.metric("Avg Tempo", round(filtered_df["tempo"].mean(), 2))

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("### Popularity Categories")
pop_category = filtered_df.groupby("popularity_category").size().reset_index(name="count")
fig = px.pie(pop_category, values="count", names="popularity_category", hole=0.5, template="plotly_dark", color_discrete_sequence=['#1DB954', '#181818', '#B3B3B3'])
st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### Energy vs Danceability")
fig = px.scatter(filtered_df.sample(min(5000, len(filtered_df))), x="danceability", y="energy", size="popularity", color="popularity", hover_data=["track_name", "artists"], template="plotly_dark", color_continuous_scale="Greens")
st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### Audio Feature Correlation")
corr_columns = ["popularity", "danceability", "energy", "loudness", "speechiness", "acousticness", "instrumentalness", "liveness", "valence", "tempo"]
corr = filtered_df[corr_columns].corr()
fig = px.imshow(corr, text_auto=True, aspect="auto", color_continuous_scale="Greens", template="plotly_dark")
st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("### Explicit Content Analysis")
    explicit = filtered_df.groupby("explicit").size().reset_index(name="tracks")
    explicit["Type"] = explicit["explicit"].map({0:"Clean", 1:"Explicit"})
    fig = px.bar(explicit, x="Type", y="tracks", template="plotly_dark", text="tracks", color_discrete_sequence=['#1DB954'])
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.markdown("### Tempo Distribution")
    fig = px.histogram(filtered_df, x="tempo", nbins=40, template="plotly_dark", color_discrete_sequence=['#1DB954'])
    st.plotly_chart(fig, use_container_width=True)
