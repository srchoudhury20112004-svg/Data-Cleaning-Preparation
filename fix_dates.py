# Convert Order Date & Ship Date
df['Order Date'] = pd.to_datetime(df['Order Date'], errors="coerce")
df['Ship Date'] = pd.to_datetime(df['Ship Date'], errors="coerce")

# Check invalid dates
df[df['Order Date'].isna()]
