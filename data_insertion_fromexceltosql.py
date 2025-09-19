from sqlalchemy import create_engine

# MySQL connection (change user/pw)
engine = create_engine("mysql+pymysql://root:yourpassword@localhost/SalesDB")

# Upload
customers.to_sql("Customers", engine, if_exists="replace", index=False)
orders.to_sql("Orders", engine, if_exists="replace", index=False)
sales.to_sql("Sales", engine, if_exists="replace", index=False)

print("Upload complete ✅")
