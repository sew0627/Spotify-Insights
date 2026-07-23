import streamlit as st

def load_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

        /* Global Theme */
        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
            background-color: #121212;
            color: #FFFFFF;
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #000000;
        }
        
        /* Sidebar Links and Text */
        section[data-testid="stSidebar"] .css-17lntkn, 
        section[data-testid="stSidebar"] p {
            color: #B3B3B3;
            font-weight: 600;
        }

        /* Remove default Streamlit header bar */
        header[data-testid="stHeader"] {
            background-color: transparent;
        }

        /* Hide Streamlit footer */
        footer {visibility: hidden;}

        /* Metric Cards */
        div[data-testid="stMetricValue"] {
            font-size: 32px;
            font-weight: 700;
            color: #FFFFFF;
        }
        
        div[data-testid="stMetricLabel"] {
            font-size: 14px;
            font-weight: 600;
            color: #B3B3B3;
        }

        /* KPI Card Box Styling */
        .metric-card {
            background-color: #181818;
            padding: 20px;
            border-radius: 8px;
            transition: background-color 0.3s ease;
            box-shadow: 0 4px 12px rgba(0,0,0,0.5);
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .metric-card:hover {
            background-color: #282828;
        }

        .metric-title {
            color: #B3B3B3;
            font-size: 14px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }

        .metric-value {
            color: #FFFFFF;
            font-size: 36px;
            font-weight: 700;
        }
        
        /* Spotify Green Accent for specific text */
        .spotify-green {
            color: #1DB954 !important;
        }

        /* Customize sliders and interactables */
        .stSlider div[data-testid="stThumbValue"], 
        .stSlider div[data-baseweb="slider"] {
            color: #1DB954 !important;
        }
        
        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 12px;
            background: transparent;
        }
        ::-webkit-scrollbar-thumb {
            background: rgba(255, 255, 255, 0.3);
            border-radius: 6px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(255, 255, 255, 0.5);
        }

        /* Plotly Chart Background Overrides */
        .js-plotly-plot .plotly .bg {
            fill: #121212 !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
