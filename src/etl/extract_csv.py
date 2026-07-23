import os
import pandas as pd

from src.utils.config import RAW_DATA_PATH
from src.utils.logger import setup_logger

logger = setup_logger()


def extract_data():
    """
    Extract Spotify dataset from CSV.

    Returns
    -------
    pandas.DataFrame
    """

    logger.info("========== EXTRACT STAGE ==========")

    # Check file exists
    if not os.path.exists(RAW_DATA_PATH):
        logger.error(f"Dataset not found: {RAW_DATA_PATH}")
        raise FileNotFoundError(f"Dataset not found: {RAW_DATA_PATH}")

    logger.info("Reading CSV file...")

    df = pd.read_csv(RAW_DATA_PATH)

    logger.info(f"Rows loaded    : {len(df)}")
    logger.info(f"Columns loaded : {len(df.columns)}")

    logger.info("Extraction completed successfully.")

    return df