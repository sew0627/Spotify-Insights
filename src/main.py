from src.etl.extract_csv import extract_data
from src.etl.transform import transform_data
from src.database.load_database import load_to_database
from src.utils.logger import setup_logger

logger = setup_logger()


def main():

    logger.info("========== SPOTIFY ETL PIPELINE STARTED ==========")

    df = extract_data()

    clean_df = transform_data(df)

    load_to_database(clean_df)

    logger.info("========== PIPELINE COMPLETED SUCCESSFULLY ==========")


if __name__ == "__main__":
    main()