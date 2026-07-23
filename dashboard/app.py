import streamlit as st

st.set_page_config(
    page_title="HarmonyIQ",
    page_icon="🎵",
    layout="wide"
)

# Use Streamlit 1.36+ Navigation to hide 'App' and manage pages natively!
pages = {
    "HarmonyIQ Dashboards": [
        st.Page("pages/1_Home.py", title="Home", icon="🏠"),
        st.Page("pages/2_Analytics.py", title="Analytics", icon="📊"),
        st.Page("pages/3_Tracks.py", title="Tracks", icon="🎵"),
        st.Page("pages/4_Genres.py", title="Genres", icon="🌎"),
    ]
}

pg = st.navigation(pages)
pg.run()
