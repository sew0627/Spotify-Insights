import streamlit as st
import pandas as pd
import plotly.express as px
from utils.database import load_tracks
from components.styles import load_css

st.set_page_config(page_title="Genres | HarmonyIQ", layout="wide")
load_css()
df = load_tracks()

st.sidebar.markdown('<h2><span class="spotify-green">Harmony</span>IQ</h2>', unsafe_allow_html=True)
st.sidebar.markdown("<br>", unsafe_allow_html=True)

selected_genre = st.sidebar.selectbox("Select Genre", ["All"] + sorted(df["track_genre"].dropna().unique()))

if selected_genre != "All":
    genre_df = df[df["track_genre"] == selected_genre]
else:
    genre_df = df

st.markdown('<h1>Genre Intelligence</h1>', unsafe_allow_html=True)
st.markdown("<p style='color: #B3B3B3;'>Discover trends and characteristics across different music genres.</p><br/>", unsafe_allow_html=True)

# KPI Cards
col1,col2,col3,col4 = st.columns(4)
with col1: st.metric("Total Genres", df["track_genre"].nunique())
with col2: st.metric("Tracks Analyzed", len(genre_df))
with col3: st.metric("Avg Popularity", round(genre_df["popularity"].mean(), 2))
with col4: st.metric("Active Artists", genre_df["artists"].nunique())

st.markdown("<br><br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("### Most Common Genres")
    genre_count = df.groupby("track_genre").size().reset_index(name="tracks").sort_values("tracks", ascending=False).head(15)
    fig = px.bar(genre_count, x="tracks", y="track_genre", orientation="h", template="plotly_dark", color_discrete_sequence=['#1DB954'])
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.markdown("### Most Popular Genres")
    popularity_genre = df.groupby("track_genre")["popularity"].mean().reset_index().sort_values("popularity", ascending=False).head(15)
    fig = px.bar(popularity_genre, x="popularity", y="track_genre", orientation="h", template="plotly_dark", color_discrete_sequence=['#1DB954'])
    st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### Energy vs Danceability by Genre")
scatter_df = df.groupby("track_genre")[["energy", "danceability", "popularity"]].mean().reset_index()
fig = px.scatter(scatter_df, x="energy", y="danceability", size="popularity", hover_name="track_genre", template="plotly_dark", color_continuous_scale="Greens", color="popularity")
st.plotly_chart(fig, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("### Audio Profile Breakdown")
    audio_genre = df.groupby("track_genre")[["energy", "danceability", "valence", "acousticness"]].mean().reset_index()
    if selected_genre != "All":
        audio_selected = audio_genre[audio_genre["track_genre"] == selected_genre]
        st.dataframe(audio_selected, use_container_width=True)
    else:
        st.dataframe(audio_genre.head(20), use_container_width=True)
with col2:
    st.markdown("### Leading Artists")
    artists = genre_df.groupby("artists").agg(tracks=("track_id", "count"), popularity=("popularity", "mean")).sort_values("popularity", ascending=False).head(10).reset_index()
    st.dataframe(artists, use_container_width=True)
