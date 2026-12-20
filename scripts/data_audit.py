import pandas as pd
import os 
print("Data Audit Project Started")

# Define the data folder path
data_folder = "data"

# Load the three CSV datasets
sales = pd.read_csv(os.path.join(data_folder, "da_sales_transactions.csv"))
products = pd.read_csv(os.path.join(data_folder, "da_product_catalogue.csv"))
customers = pd.read_csv(os.path.join(data_folder, "da_customer_profiles.csv"))

print("\nAll datasets loaded successfully!")

print("Sales shape:", sales.shape)
print("Products shape:", products.shape)
print("Customers shape:", customers.shape)


# Check missing values in each dataset

print("\n--- MISSING VALUE REPORT ---")

datasets = {
    "Sales": sales,
    "Products": products,
    "Customers": customers
}

for name, df in datasets.items():
    print(f"\n{name} Dataset")
    print(df.isnull().sum())


# Check duplicate records

print("\n--- DUPLICATE RECORD REPORT ---")

for name, df in datasets.items():
    duplicates = df.duplicated().sum()

    print(f"\n{name} Dataset")
    print("Duplicate rows:", duplicates)


# Check duplicate IDs

print("\n--- DUPLICATE ID REPORT ---")

id_columns = {
    "Sales": (sales, "Transaction_ID"),
    "Products": (products, "Product_ID"),
    "Customers": (customers, "Customer_ID")
}

for name, (df, column) in id_columns.items():
    count = df[column].duplicated().sum()

    print(f"\n{name} Dataset")
    print(f"Duplicate {column}: {count}")


# Check data types

print("\n--- DATA TYPE REPORT ---")

for name, df in datasets.items():
    print(f"\n{name} Dataset")
    print(df.dtypes)


# Convert date columns into datetime format

sales["Date"] = pd.to_datetime(sales["Date"], errors="coerce")

customers["First_Purchase_Date"] = pd.to_datetime(
    customers["First_Purchase_Date"], errors="coerce"
)

customers["Last_Purchase_Date"] = pd.to_datetime(
    customers["Last_Purchase_Date"], errors="coerce"
)

print("\n--- DATE CONVERSION REPORT ---")

print("Sales invalid dates:", sales["Date"].isna().sum())

print("Customer invalid first purchase dates:",
      customers["First_Purchase_Date"].isna().sum())

print("Customer invalid last purchase dates:",
      customers["Last_Purchase_Date"].isna().sum())


# Check whether last purchase is before first purchase

print("\n--- CUSTOMER DATE VALIDATION ---")

invalid_date_order = customers[
    customers["Last_Purchase_Date"] < customers["First_Purchase_Date"]
]

print("Invalid date order records:", len(invalid_date_order))

print("\nRecords with invalid date order:")
print(invalid_date_order[
    ["Customer_ID", "First_Purchase_Date", "Last_Purchase_Date"]
])


# Check numerical data quality

print("\n--- NUMERICAL VALIDATION ---")

print("\nSales Dataset")
print("Zero or negative units:", (sales["Units"] <= 0).sum())
print("Negative unit prices:", (sales["Unit_Price"] < 0).sum())
print("Invalid discounts:",
      ((sales["Discount_Pct"] < 0) |
       (sales["Discount_Pct"] > 100)).sum())

print("\nProducts Dataset")
print("Negative MRP:", (products["MRP"] < 0).sum())
print("Negative COGS:", (products["COGS"] < 0).sum())
print("Negative stock:", (products["Stock_Units"] < 0).sum())

print("\nCustomers Dataset")
print("Negative orders:", (customers["Total_Orders"] < 0).sum())
print("Negative revenue:", (customers["Total_Revenue"] < 0).sum())


# Check unique categorical values

print("\n--- CATEGORICAL VALUE REPORT ---")

categorical_columns = {
    "Sales": (sales, ["Category", "Channel", "City"]),
    "Products": (products, ["Category"]),
    "Customers": (customers, ["City", "Age_Band", "Gender",
                              "Acquisition_Channel"])
}

for name, (df, columns) in categorical_columns.items():
    print(f"\n{name} Dataset")

    for column in columns:
        print(f"\n{column}:")
        print(sorted(df[column].dropna().unique()))


# Check relationships between datasets

print("\n--- REFERENTIAL INTEGRITY REPORT ---")

# Check whether sales Product_ID exists in product catalogue
missing_products = sales[
    ~sales["Product_ID"].isin(products["Product_ID"])
]

# Check whether sales Customer_ID exists in customer profiles
missing_customers = sales[
    ~sales["Customer_ID"].isin(customers["Customer_ID"])
]

# Compare sales category with product catalogue category
product_categories = sales.merge(
    products[["Product_ID", "Category"]],
    on="Product_ID",
    how="left",
    suffixes=("_sales", "_catalogue")
)

category_mismatches = product_categories[
    product_categories["Category_sales"] !=
    product_categories["Category_catalogue"]
]

print("Sales records with unknown Product_ID:",
      len(missing_products))

print("Sales records with unknown Customer_ID:",
      len(missing_customers))

print("Product category mismatches:",
      len(category_mismatches))


# Investigate category mismatches

print("\n--- CATEGORY MISMATCH DETAILS ---")

print(
    category_mismatches[
        ["Product_ID", "Category_sales", "Category_catalogue"]
    ].head(15).to_string(index=False)
)

print("\nMismatch count by category:")

print(
    category_mismatches["Category_sales"].value_counts()
)


# Check how many categories each product has in sales

print("\n--- PRODUCT CATEGORY CONSISTENCY ---")

product_category_check = (
    sales.groupby("Product_ID")["Category"]
    .nunique()
)

print("Products with multiple sales categories:",
      (product_category_check > 1).sum())

print("\nCategory count for each product:")
print(product_category_check.to_string())

print("\nProducts with multiple categories:")
print(product_category_check[
    product_category_check > 1
])


# Create a cleaned copy of the sales dataset

sales_clean = sales.copy()

# Create Product ID to Category mapping
category_mapping = products.set_index("Product_ID")["Category"]

# Correct sales categories using the product catalogue
sales_clean["Category"] = (
    sales_clean["Product_ID"].map(category_mapping)
)

# Verify the correction
print("\n--- CATEGORY CLEANING REPORT ---")

print("Original sales records:", len(sales))
print("Cleaned sales records:", len(sales_clean))

print("Remaining missing categories:",
      sales_clean["Category"].isna().sum())

print("Remaining category mismatches:",
      (
          sales_clean["Category"] !=
          sales_clean["Product_ID"].map(category_mapping)
      ).sum())

print("\nCorrected category distribution:")
print(sales_clean["Category"].value_counts())


# Save cleaned sales dataset

sales_clean.to_csv(
    "cleaned_data/da_sales_transactions_cleaned.csv",
    index=False
)

print("\nCleaned Sales dataset saved successfully!")


# Save invalid customer date records for review

invalid_date_order.to_csv(
    "reports/invalid_customer_dates.csv",
    index=False
)

print("Invalid customer records saved successfully!")
print("Records requiring investigation:", len(invalid_date_order))


# Investigate customer records with invalid date order

print("\n--- CUSTOMER DATE ISSUE ANALYSIS ---")

print("Total affected customers:", len(invalid_date_order))

print("Customers with zero orders:",
      (invalid_date_order["Total_Orders"] == 0).sum())

print("Customers with one or more orders:",
      (invalid_date_order["Total_Orders"] > 0).sum())

print("\nOrder count summary:")
print(invalid_date_order["Total_Orders"].describe())


# Create cleaned customer dataset

customers_clean = customers.copy()

# Add a data quality flag
customers_clean["Date_Validation_Status"] = "Valid"

customers_clean.loc[
    invalid_date_order.index,
    "Date_Validation_Status"
] = "Review Required"

print("\n--- CUSTOMER CLEANING REPORT ---")

print(customers_clean["Date_Validation_Status"].value_counts())

# Save cleaned customer dataset

customers_clean.to_csv(
    "cleaned_data/da_customer_profiles_cleaned.csv",
    index=False
)

print("\nCleaned Customer dataset saved successfully!")

# Create cleaned product dataset

products_clean = products.copy()

print("\n--- PRODUCT CLEANING REPORT ---")

print("Total product records:", len(products_clean))
print("Missing values:", products_clean.isnull().sum().sum())
print("Duplicate rows:", products_clean.duplicated().sum())
print("Duplicate Product IDs:", products_clean["Product_ID"].duplicated().sum())

print("Invalid MRP:", (products_clean["MRP"] < 0).sum())
print("Invalid COGS:", (products_clean["COGS"] < 0).sum())
print("Invalid Stock:", (products_clean["Stock_Units"] < 0).sum())

# Save cleaned product dataset

products_clean.to_csv(
    "cleaned_data/da_product_catalogue_cleaned.csv",
    index=False
)

print("\nCleaned Product dataset saved successfully!")