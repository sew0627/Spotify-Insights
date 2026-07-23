import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

from src.api.api_config import CLIENT_ID, CLIENT_SECRET


class SpotifyAPI:
    def __init__(self):
        auth_manager = SpotifyClientCredentials(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET
        )

        self.client = spotipy.Spotify(auth_manager=auth_manager)