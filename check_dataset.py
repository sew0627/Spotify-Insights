import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/spotify_tracks.csv")

print("=" * 60)
print("First 5 Rows")
print("=" * 60)
print(df.head())

print("\n")

print("=" * 60)
print("Columns")
print("=" * 60)
print(df.columns.tolist())

print("\n")

print("=" * 60)
print("Shape")
print("=" * 60)
print(df.shape)

print("\n")

print("=" * 60)
print("Data Types")
print("=" * 60)
print(df.info())

print("\n")

print("=" * 60)
print("Missing Values")
print("=" * 60)
print(df.isnull().sum())

print("\n")

print("=" * 60)
print("Duplicate Rows")
print("=" * 60)
print(df.duplicated().sum())