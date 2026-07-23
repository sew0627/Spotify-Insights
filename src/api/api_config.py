import os
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

if not CLIENT_ID:
    raise ValueError("SPOTIFY_CLIENT_ID not found in .env")

if not CLIENT_SECRET:
    raise ValueError("SPOTIFY_CLIENT_SECRET not found in .env")