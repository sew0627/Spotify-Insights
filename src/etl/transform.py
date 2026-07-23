import pandas as pd

from src.utils.config import PROCESSED_DATA_PATH
from src.utils.logger import setup_logger

logger = setup_logger()


def remove_duplicates(df):
    """Remove duplicate rows."""
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)

    logger.info(f"Removed {before - after} duplicate rows.")

    return df


def handle_missing_values(df):
    """Remove rows with missing critical values."""
    before = len(df)

    df = df.dropna(
        subset=[
            "artists",
            "album_name",
            "track_name"
        ]
    )

    after = len(df)

    logger.info(f"Removed {before - after} rows with missing values.")

    return df


def clean_text_columns(df):
    """Remove extra spaces from text columns."""

    columns = [
        "artists",
        "album_name",
        "track_name",
        "track_genre"
    ]

    for column in columns:
        df[column] = df[column].astype(str).str.strip()

    logger.info("Cleaned text columns.")

    return df


def create_duration_minutes(df):
    """Convert duration from milliseconds to minutes."""

    df["duration_minutes"] = (
        df["duration_ms"] / 60000
    ).round(2)

    logger.info("Created duration_minutes column.")

    return df


def create_popularity_category(df):
    """Create popularity category."""

    def categorize(popularity):

        if popularity <= 25:
            return "Low"

        elif popularity <= 50:
            return "Medium"

        elif popularity <= 75:
            return "High"

        else:
            return "Very High"

    df["popularity_category"] = df["popularity"].apply(categorize)

    logger.info("Created popularity_category column.")

    return df


def create_energy_level(df):
    """Create energy level category."""

    def categorize(energy):

        if energy < 0.40:
            return "Low"

        elif energy < 0.70:
            return "Medium"

        else:
            return "High"

    df["energy_level"] = df["energy"].apply(categorize)

    logger.info("Created energy_level column.")

    return df


def save_processed_data(df):
    """Save processed dataset."""

    df.to_csv(
        PROCESSED_DATA_PATH,
        index=False
    )

    logger.info(f"Processed dataset saved to:\n{PROCESSED_DATA_PATH}")


def transform_data(df):
    """
    Execute the complete transformation pipeline.
    """

    logger.info("========== TRANSFORM STAGE ==========")

    df = remove_duplicates(df)

    df = handle_missing_values(df)

    df = clean_text_columns(df)

    df = create_duration_minutes(df)

    df = create_popularity_category(df)

    df = create_energy_level(df)

    save_processed_data(df)

    logger.info("Transformation completed successfully.")


    logger.info("========== DATA QUALITY REPORT ==========")
    logger.info(f"Final Rows    : {len(df)}")
    logger.info(f"Final Columns : {len(df.columns)}")
    logger.info(f"Missing Values: {df.isnull().sum().sum()}")
    logger.info(f"Duplicate Rows: {df.duplicated().sum()}")

    return df