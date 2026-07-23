from src.etl.extract_csv import extract_data
from src.etl.transform import transform_data

df = extract_data()

clean_df = transform_data(df)

print(clean_df.head())

print("\nShape:")
print(clean_df.shape)

print("\nNew Columns:")
print(clean_df.columns.tolist())