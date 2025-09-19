# Check Row ID uniqueness
print("Row ID unique?", df['Row ID'].is_unique)

# Example: filter extreme shipping delays
df['Ship_Delay'] = (df['Ship Date'] - df['Order Date']).dt.days
df = df[df['Ship_Delay'] >= 0]  # remove negative delays
