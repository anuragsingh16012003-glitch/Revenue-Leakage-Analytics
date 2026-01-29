import pandas as pd
sales = pd.read_csv(
    'C:/Users/Admin/Desktop/Revenue-Leakage-Analytics/data/raw/superstore_sales.csv',
    encoding='latin1'
)

print("Data loaded successfully")
print("Shape:", sales.shape)
print("Columns:", list(sales.columns))
sales['Order Date'] = pd.to_datetime(
    sales['Order Date'],
    errors='coerce',
    format='mixed'
)

sales['Ship Date'] = pd.to_datetime(
    sales['Ship Date'],
    errors='coerce',
    format='mixed'
)
print("Invalid Order Dates:", sales['Order Date'].isna().sum())
print("Invalid Ship Dates:", sales['Ship Date'].isna().sum())
sales['delivery_days'] = (
    sales['Ship Date'] - sales['Order Date']
).dt.days
sales['discount_loss'] = sales['Sales'] * sales['Discount']
sales['delay_loss'] = sales.apply(
    lambda x: x['Sales'] * 0.05 if x['delivery_days'] > 5 else 0,
    axis=1
)
sales['profit_leakage'] = sales['Profit'].apply(
    lambda x: abs(x) if x < 0 else 0
)
sales['total_leakage'] = (
    sales['discount_loss'] +
    sales['delay_loss'] +
    sales['profit_leakage']
)
print("\nLeakage sample preview:")
print(
    sales[
        [
            'Sales',
            'Discount',
            'delivery_days',
            'discount_loss',
            'delay_loss',
            'profit_leakage',
            'total_leakage'
        ]
    ].head()
)
sales.to_csv(
    'C:/Users/Admin/Desktop/Revenue-Leakage-Analytics/data/cleaned/sales_clean.csv',
    index=False
)

print("\n✅ sales_clean.csv created successfully")
