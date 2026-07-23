from src.database.database import Database


def create_tables():

    db = Database()

    # Historical dataset
    db.execute("""
    CREATE TABLE IF NOT EXISTS historical_tracks(
        track_id TEXT PRIMARY KEY,
        track_name TEXT,
        artist_name TEXT,
        album_name TEXT,
        popularity INTEGER,
        duration_ms INTEGER,
        explicit INTEGER,
        danceability REAL,
        energy REAL,
        key INTEGER,
        loudness REAL,
        mode INTEGER,
        speechiness REAL,
        acousticness REAL,
        instrumentalness REAL,
        liveness REAL,
        valence REAL,
        tempo REAL,
        time_signature INTEGER,
        track_genre TEXT
    );
    """)

    # Live Spotify data
    db.execute("""
    CREATE TABLE IF NOT EXISTS live_tracks(
        track_id TEXT PRIMARY KEY,
        track_name TEXT,
        artist_id TEXT,
        album_id TEXT,
        popularity INTEGER,
        fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # Artist metadata
    db.execute("""
    CREATE TABLE IF NOT EXISTS artists(
        artist_id TEXT PRIMARY KEY,
        artist_name TEXT,
        followers INTEGER,
        popularity INTEGER,
        genres TEXT
    );
    """)

    # Album metadata
    db.execute("""
    CREATE TABLE IF NOT EXISTS albums(
        album_id TEXT PRIMARY KEY,
        album_name TEXT,
        release_date TEXT,
        total_tracks INTEGER
    );
    """)

    # Analytics table
    db.execute("""
    CREATE TABLE IF NOT EXISTS merged_tracks(
        track_id TEXT PRIMARY KEY,
        track_name TEXT,
        artist_name TEXT,
        album_name TEXT,
        popularity INTEGER,
        track_genre TEXT
    );
    """)

    # API log
    db.execute("""
    CREATE TABLE IF NOT EXISTS api_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sync_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        records_synced INTEGER,
        status TEXT
    );
    """)

    db.close()


if __name__ == "__main__":
    create_tables()