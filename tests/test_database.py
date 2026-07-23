from src.etl.extract_csv import extract_data
from src.etl.transform import transform_data
from src.database.load_database import load_to_database

df = extract_data()

clean_df = transform_data(df)

load_to_database(clean_df)

print("Database loaded successfully!")