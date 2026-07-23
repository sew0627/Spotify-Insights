import os
import sqlite3

from src.utils.config import DATABASE_PATH
from src.utils.logger import setup_logger

logger = setup_logger()


def load_to_database(df):
    """
    Load transformed dataframe into SQLite database.
    """

    logger.info("========== LOAD STAGE ==========")

    # Create database folder if it doesn't exist
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    try:
        connection = sqlite3.connect(DATABASE_PATH)

        logger.info("Connected to SQLite database.")

        df.to_sql(
            "tracks",
            connection,
            if_exists="replace",
            index=False
        )

        logger.info(f"{len(df)} records loaded into 'tracks' table.")

        cursor = connection.cursor()

        # Create indexes for faster queries
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_artist
            ON tracks(artists);
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_genre
            ON tracks(track_genre);
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_popularity
            ON tracks(popularity);
        """)

        connection.commit()

        logger.info("Indexes created successfully.")

    except Exception as e:
        logger.error(f"Database Error: {e}")
        raise

    finally:
        connection.close()
        logger.info("Database connection closed.")