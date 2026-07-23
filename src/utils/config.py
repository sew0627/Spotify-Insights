import os

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Data paths
RAW_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "spotify_tracks.csv"
)

PROCESSED_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "cleaned_tracks.csv"
)


# Database path
DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "spotify.db"
)


# Log path
LOG_PATH = os.path.join(
    BASE_DIR,
    "logs",
    "pipeline.log"
)