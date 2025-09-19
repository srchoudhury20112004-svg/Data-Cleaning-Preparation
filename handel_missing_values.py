# Shape of dataset
print("Rows, Columns:", df.shape)

# Column names
print("Columns:", df.columns.tolist())

# Info about datatypes & nulls
df.info()

# Summary statistics
df.describe(include="all")
