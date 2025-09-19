# Customers table
customers = df[['Customer ID', 'Customer Name', 'Segment', 'Country', 'City']].drop_duplicates()

# Orders table
orders = df[['Order ID', 'Order Date', 'Ship Date', 'Ship Mode', 'Customer ID']].drop_duplicates()

# Sales table
sales = df[['Row ID', 'Order ID']]
