import streamlit as st

def metric_card(title, value, icon=""):
    # Render native Spotify style metric card
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{icon} {title}</div>
            <div class="metric-value">{value:,}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
