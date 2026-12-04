import pandas as pd

# Load dataset
df = pd.read_excel("data/Online Retail.xlsx")

# Display first 5 rows
print(df.head())

# Display dataset information
print(df.info())

# Display dataset shape
print("Dataset Shape:", df.shape)

# Display missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())


# Create a copy for data cleaning
cleaned_df = df.copy()

#  Check original data
print("Original Dataset Shape:", cleaned_df.shape)

# Remove duplicate rows
cleaned_df = cleaned_df.drop_duplicates()

print("\nShape After Removing Duplicates:")
print(cleaned_df.shape)

#  Handle missing values
cleaned_df = cleaned_df.dropna(subset=["Description"])

print("\nShape After Removing Missing Descriptions:")
print(cleaned_df.shape)

# Remove invalid quantities and prices
cleaned_df = cleaned_df[
    (cleaned_df["Quantity"] > 0) &
    (cleaned_df["UnitPrice"] > 0)
]

print("\nShape After Removing Invalid Values:")
print(cleaned_df.shape)

#  Create Revenue column
cleaned_df["Revenue"] = (
    cleaned_df["Quantity"] * cleaned_df["UnitPrice"]
)

# Final dataset information
print("\nFinal Dataset Shape:", cleaned_df.shape)

print("\nRemaining Missing Values:")
print(cleaned_df.isnull().sum())

print("\nRemaining Duplicate Rows:")
print(cleaned_df.duplicated().sum())

print("\nFinal Dataset Preview:")
print(cleaned_df.head())

print("\nFinal Dataset Information:")
print(cleaned_df.info())


#  Reset index
cleaned_df = cleaned_df.reset_index(drop=True)

#  Save cleaned dataset
cleaned_df.to_csv("data/cleaned_online_retail.csv", index=False)

print("\nCleaned dataset saved successfully!")