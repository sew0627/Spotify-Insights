import streamlit as st
import pandas as pd
import plotly.express as px
from utils.database import load_tracks
from components.styles import load_css

st.set_page_config(page_title="Tracks | HarmonyIQ", layout="wide")
load_css()
df = load_tracks()

st.sidebar.markdown('<h2><span class="spotify-green">Harmony</span>IQ</h2>', unsafe_allow_html=True)
st.sidebar.markdown("<br>", unsafe_allow_html=True)

genres = sorted(df["track_genre"].dropna().unique())
selected_genre = st.sidebar.selectbox("Filter by Genre", ["All"] + genres)
popularity = st.sidebar.slider("Popularity Range", min_value=0, max_value=100, value=(0,100))
explicit_filter = st.sidebar.selectbox("Content Type", ["All", "Clean", "Explicit"])

filtered_df = df.copy()
if selected_genre != "All":
    filtered_df = filtered_df[filtered_df["track_genre"] == selected_genre]

filtered_df = filtered_df[(filtered_df["popularity"] >= popularity[0]) & (filtered_df["popularity"] <= popularity[1])]

if explicit_filter == "Clean":
    filtered_df = filtered_df[filtered_df["explicit"] == 0]
elif explicit_filter == "Explicit":
    filtered_df = filtered_df[filtered_df["explicit"] == 1]

st.markdown('<h1>Track Explorer</h1>', unsafe_allow_html=True)
st.markdown("<p style='color: #B3B3B3;'>Search and analyze tracks across the platform.</p><br/>", unsafe_allow_html=True)

search = st.text_input("Search Track or Artist", placeholder="Start typing...")
if search:
    filtered_df = filtered_df[filtered_df["track_name"].str.contains(search, case=False, na=False) | filtered_df["artists"].str.contains(search, case=False, na=False)]

col1,col2,col3 = st.columns(3)
with col1: st.metric("Tracks Found", len(filtered_df))
with col2: st.metric("Avg Popularity", round(filtered_df["popularity"].mean(), 2) if len(filtered_df)>0 else 0)
with col3: st.metric("Artists", filtered_df["artists"].nunique())

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("### Track Library")

display_df = filtered_df[["track_name", "artists", "album_name", "track_genre", "popularity", "duration_minutes"]].sort_values("popularity", ascending=False).head(100)
st.dataframe(display_df, use_container_width=True)

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("### Track Audio Profile")

if len(filtered_df) > 0:
    selected_track = st.selectbox("Select Track", filtered_df["track_name"].head(100))
    track = filtered_df[filtered_df["track_name"] == selected_track].iloc[0]

    col1,col2 = st.columns(2)
    with col1:
        st.markdown(
            f"""
            <div style="background-color: #181818; padding: 30px; border-radius: 8px;">
                <h2 style="margin-top:0;">{track['track_name']}</h2>
                <p style="color:#B3B3B3; font-size:1.1rem; margin-bottom: 20px;">{track['artists']}</p>
                <p><strong>Genre:</strong> {track['track_genre']}</p>
                <p><strong>Popularity:</strong> <span class="spotify-green">{track['popularity']}</span></p>
                <p><strong>Duration:</strong> {round(track['duration_minutes'],2)} minutes</p>
            </div>
            """, unsafe_allow_html=True
        )

    with col2:
        audio_df = pd.DataFrame({
            "Feature": ["Danceability", "Energy", "Valence", "Acousticness", "Speechiness"],
            "Value": [track["danceability"], track["energy"], track["valence"], track["acousticness"], track["speechiness"]]
        })
        fig = px.bar(audio_df, x="Feature", y="Value", template="plotly_dark", color_discrete_sequence=['#1DB954'])
        st.plotly_chart(fig, use_container_width=True)
