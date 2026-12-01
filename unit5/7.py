import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Priya"],
    "Age": [20, None, 22],
    "Marks": [80, 65, None]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nAfter dropna():")
print(df.dropna())

print("\nAfter fillna(0):")
print(df.fillna(0))
