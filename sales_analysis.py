# =========================================
# 📊 SALES DATA ANALYSIS (FINAL VERSION)
# =========================================

import pandas as pd

# =========================================
# 📥 LOAD DATA (AUTO-DETECT FIX)
# =========================================

# This line automatically detects separator (comma or tab)
df = pd.read_csv('sales_data.csv', sep=None, engine='python')

# =========================================
# 🔍 CHECK COLUMNS (IMPORTANT DEBUG)
# =========================================

print("\n📌 Columns detected:")
print(df.columns)

# If still 1 column, manually split it
if len(df.columns) == 1:
    print("\n⚠️ Fixing column issue automatically...")
    df = df[df.columns[0]].str.split('\t', expand=True)
    df.columns = ['Date', 'Product', 'Quantity', 'Price', 'Customer_ID', 'Region', 'Total_Sales']

# =========================================
# 🔍 EXPLORE DATA
# =========================================

print("\n📌 First 5 Rows:")
print(df.head())

print("\n📊 Dataset Info:")
print(df.info())

print("\n📏 Shape:")
print(df.shape)

print("\n❗ Missing Values:")
print(df.isnull().sum())

# =========================================
# 🧹 DATA CLEANING
# =========================================

# Remove duplicates
df = df.drop_duplicates()

# Convert data types
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df['Total_Sales'] = pd.to_numeric(df['Total_Sales'], errors='coerce')

# Convert Date
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# =========================================
# 📊 DATA ANALYSIS
# =========================================

total_revenue = df['Total_Sales'].sum()
average_sales = df['Total_Sales'].mean()
max_sale = df['Total_Sales'].max()
min_sale = df['Total_Sales'].min()

best_product = df.groupby('Product')['Quantity'].sum().idxmax()

sales_by_region = df.groupby('Region')['Total_Sales'].sum()

# =========================================
# 📄 FINAL REPORT
# =========================================

print("\n" + "="*40)
print("📊 SALES ANALYSIS REPORT")
print("="*40)

print(f"💰 Total Revenue       : ₹{total_revenue:,.2f}")
print(f"📈 Average Sale        : ₹{average_sales:,.2f}")
print(f"🏆 Highest Sale        : ₹{max_sale:,.2f}")
print(f"📉 Lowest Sale         : ₹{min_sale:,.2f}")
print(f"🔥 Best Product        : {best_product}")

print("\n🌍 Sales by Region:")
print(sales_by_region)

print("="*40)

# =========================================
# ✅ END
# =========================================