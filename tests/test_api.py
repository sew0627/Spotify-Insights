from src.api.spotify_api import SpotifyAPI

spotify = SpotifyAPI()

results = spotify.client.search(q="Shape of You", type="track", limit=1)

print(results["tracks"]["items"][0]["name"])