from src.etl.extract_csv import extract_data

df = extract_data()

print(df.head())
print()
print(df.shape)