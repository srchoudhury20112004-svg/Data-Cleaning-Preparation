# Save back to Excel
with pd.ExcelWriter(r"C:\Users\<your-username>\Desktop\Salesproject\Cleaned_Sales.xlsx") as writer:
    customers.to_excel(writer, sheet_name="Customers", index=False)
    orders.to_excel(writer, sheet_name="Orders", index=False)
    sales.to_excel(writer, sheet_name="Sales", index=False)
