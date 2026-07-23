import sqlite3
import pandas as pd
import streamlit as st


@st.cache_data
def load_tracks():

    conn = sqlite3.connect(
        "database/spotify.db"
    )

    df = pd.read_sql(
        """
        SELECT *
        FROM tracks
        """,
        conn
    )

    conn.close()

    return df
