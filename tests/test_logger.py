from src.utils.logger import setup_logger


logger = setup_logger()


logger.info("Spotify ETL Pipeline Started")

logger.info("Logger configuration successful")

logger.warning("This is a test warning")

logger.error("This is a test error")