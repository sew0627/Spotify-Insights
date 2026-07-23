import streamlit as st
import pandas as pd
from utils.database import load_tracks
from components.styles import load_css
from components.cards import metric_card
from components.charts import (
    popularity_chart,
    genre_chart,
    audio_chart
)

st.set_page_config(
    page_title="Home | HarmonyIQ",
    layout="wide"
)
load_css()
df = load_tracks()

# Sidebar
st.sidebar.markdown('<h2><span class="spotify-green">Harmony</span>IQ</h2>', unsafe_allow_html=True)
st.sidebar.markdown("<br>", unsafe_allow_html=True)
genre = st.sidebar.selectbox("Filter by Genre", ["All"] + sorted(df["track_genre"].unique()))

if genre != "All":
    filtered_df = df[df["track_genre"] == genre]
else:
    filtered_df = df

# Header and Description
st.markdown('<h1><span class="spotify-green">Harmony</span>IQ Dashboard</h1>', unsafe_allow_html=True)

st.markdown(
    """
    <div style="background-color: #181818; padding: 25px; border-radius: 8px; border-left: 5px solid #1DB954; margin-bottom: 30px;">
        <h3 style="margin-top: 0; color: #FFFFFF;">Welcome to your Music Intelligence Platform</h3>
        <p style="color: #B3B3B3; font-size: 1.1rem; line-height: 1.6;">
            HarmonyIQ processes over <strong>114,000+</strong> global Spotify tracks to uncover the hidden mathematics of music. 
            By analyzing audio characteristics like danceability, energy, and acousticness, we can identify exactly what makes a track viral. 
            <br><br>
            Use the filters on the left to drill down into specific genres, or explore our dedicated 
            <span class="spotify-green">Analytics</span>, <span class="spotify-green">Tracks</span>, and <span class="spotify-green">Genres</span> pages for deeper insights into the global music market.
        </p>
    </div>
    """, 
    unsafe_allow_html=True
)
# KPI CARDS
col1,col2,col3,col4 = st.columns(4)
with col1:
    metric_card("Total Tracks", len(filtered_df), "")
with col2:
    metric_card("Unique Artists", filtered_df["artists"].nunique(), "")
with col3:
    metric_card("Genres Analyzed", filtered_df["track_genre"].nunique(), "")
with col4:
    metric_card("Avg Popularity", round(filtered_df["popularity"].mean(),1), "")

st.markdown("<br><br>", unsafe_allow_html=True)

# Charts
with st.container():
    st.markdown(
        """
        <div style="background-color: #181818; padding: 20px; border-radius: 8px;">
            <h3 style="color: #1DB954; margin-top: 0; margin-bottom: 0;">Popularity Distribution</h3>
            <p style="color: #B3B3B3; font-size: 0.9rem;">Distribution of track popularity scores across the dataset.</p>
        </div>
        """, unsafe_allow_html=True
    )
    st.plotly_chart(popularity_chart(filtered_df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
col1,col2 = st.columns(2)
with col1:
    with st.container():
        st.markdown(
            """
            <div style="background-color: #181818; padding: 20px; border-radius: 8px;">
                <h3 style="color: #1DB954; margin-top: 0; margin-bottom: 0;">Top Genres</h3>
            </div>
            """, unsafe_allow_html=True
        )
        st.plotly_chart(genre_chart(filtered_df), use_container_width=True)
with col2:
    with st.container():
        st.markdown(
            """
            <div style="background-color: #181818; padding: 20px; border-radius: 8px;">
                <h3 style="color: #1DB954; margin-top: 0; margin-bottom: 0;">Audio Profile</h3>
            </div>
            """, unsafe_allow_html=True
        )
        st.plotly_chart(audio_chart(filtered_df), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<h3 style="color: #FFFFFF; border-bottom: 1px solid #282828; padding-bottom: 10px;">Most Popular Tracks</h3>', unsafe_allow_html=True)
top_tracks = filtered_df[["track_name", "artists", "track_genre", "popularity"]].sort_values("popularity", ascending=False).head(10)
st.dataframe(top_tracks, use_container_width=True, hide_index=True)
