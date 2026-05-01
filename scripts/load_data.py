import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/Electric_Vehicle_Population_Data.csv")

print("="*60)
print("DATASET SHAPE")
print("="*60)
print(df.shape)

print("\n" + "="*60)
print("COLUMNS")
print("="*60)
print(df.columns.tolist())

print("\n" + "="*60)
print("FIRST 5 ROWS")
print("="*60)
print(df.head())

print("\n" + "="*60)
print("MISSING VALUES")
print("="*60)
print(df.isnull().sum().sort_values(ascending=False).head(20))

print("\n" + "="*60)
print("DATA TYPES")
print("="*60)
print(df.dtypes)
