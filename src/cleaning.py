import pandas as pd


# ---------------------------------------------------------
# Load CSV files
# ---------------------------------------------------------

def load_data():

    orders = pd.read_csv("data/orders.csv")
    customers = pd.read_csv("data/customers.csv")
    products = pd.read_csv("data/products.csv")
    locations = pd.read_csv("data/locations.csv")
    months = pd.read_csv("data/months.csv")

    return orders, customers, products, locations, months


# ---------------------------------------------------------
# Clean Orders Data
# ---------------------------------------------------------

def clean_orders(orders):

    orders = orders.copy()

    # Remove duplicate orders
    orders = orders.drop_duplicates(
        subset="order_id"
    )

    # Remove rows with missing important values
    orders = orders.dropna(
        subset=[
            "order_id",
            "customer_id",
            "product_id",
            "month_idx",
            "quantity",
            "unit_price",
            "revenue"
        ]
    )

    # Quantity must be positive
    orders = orders[
        orders["quantity"] > 0
    ]

    # Unit price must be positive
    orders = orders[
        orders["unit_price"] > 0
    ]

    # Revenue must not be negative
    orders = orders[
        orders["revenue"] >= 0
    ]

    # -----------------------------------------------------
    # Convert refunded column safely
    # -----------------------------------------------------

    if orders["refunded"].dtype == "object":

        orders["refunded"] = (
            orders["refunded"]
            .astype(str)
            .str.strip()
            .str.lower()
            .map({
                "true": True,
                "false": False
            })
        )

    orders["refunded"] = orders["refunded"].fillna(False)

    # -----------------------------------------------------
    # Check calculated revenue
    # -----------------------------------------------------

    orders["calculated_revenue"] = (
        orders["quantity"] *
        orders["unit_price"]
    )

    # Check whether stored revenue matches
    # quantity × unit_price

    orders["revenue_check"] = (
        orders["revenue"]
        .round(2)
        ==
        orders["calculated_revenue"]
        .round(2)
    )

    return orders


# ---------------------------------------------------------
# Clean Customers Data
# ---------------------------------------------------------

def clean_customers(customers):

    customers = customers.copy()

    # Remove duplicate customers
    customers = customers.drop_duplicates(
        subset="customer_id"
    )

    # Remove customers without an ID
    customers = customers.dropna(
        subset=["customer_id"]
    )

    # Clean text columns
    for column in customers.select_dtypes(
        include="object"
    ).columns:

        customers[column] = (
            customers[column]
            .astype(str)
            .str.strip()
        )

    return customers


# ---------------------------------------------------------
# Clean Products Data
# ---------------------------------------------------------

def clean_products(products):

    products = products.copy()

    # Remove duplicate products
    products = products.drop_duplicates(
        subset="product_id"
    )

    # Remove products without ID
    products = products.dropna(
        subset=["product_id"]
    )

    # Clean text columns
    for column in products.select_dtypes(
        include="object"
    ).columns:

        products[column] = (
            products[column]
            .astype(str)
            .str.strip()
        )

    return products


# ---------------------------------------------------------
# Clean Locations Data
# ---------------------------------------------------------

def clean_locations(locations):

    locations = locations.copy()

    # Remove duplicate rows
    locations = locations.drop_duplicates()

    # Remove completely empty rows
    locations = locations.dropna(
        how="all"
    )

    # Clean text columns
    for column in locations.select_dtypes(
        include="object"
    ).columns:

        locations[column] = (
            locations[column]
            .astype(str)
            .str.strip()
        )

    return locations


# ---------------------------------------------------------
# Clean Months Data
# ---------------------------------------------------------

def clean_months(months):

    months = months.copy()

    # Remove duplicate rows
    months = months.drop_duplicates()

    # Remove completely empty rows
    months = months.dropna(
        how="all"
    )

    return months


# ---------------------------------------------------------
# Clean All Data
# ---------------------------------------------------------

def normalize_columns(df):
    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    return df



def clean_all_data():

    (
        orders,
        customers,
        products,
        locations,
        months
    ) = load_data()

    # Normalize column names immediately after loading
    orders = normalize_columns(orders)
    customers = normalize_columns(customers)
    products = normalize_columns(products)
    locations = normalize_columns(locations)
    months = normalize_columns(months)

    # Clean data
    orders = clean_orders(orders)
    customers = clean_customers(customers)
    products = clean_products(products)
    locations = clean_locations(locations)
    months = clean_months(months)

    return (
        orders,
        customers,
        products,
        locations,
        months
    )


# ---------------------------------------------------------
# Test the Cleaning Process
# ---------------------------------------------------------

if __name__ == "__main__":

    (
        orders,
        customers,
        products,
        locations,
        months
    ) = clean_all_data()

    print(
        "\n========== DATA CLEANING REPORT ==========\n"
    )

    print(
        f"Orders     : {len(orders):,}"
    )

    print(
        f"Customers  : {len(customers):,}"
    )

    print(
        f"Products   : {len(products):,}"
    )

    print(
        f"Locations  : {len(locations):,}"
    )

    print(
        f"Months     : {len(months):,}"
    )

    print(
        "\nMissing values in orders:"
    )

    print(
        orders.isnull().sum()
    )

    print(
        "\nRevenue validation:"
    )

    print(
        orders["revenue_check"]
        .value_counts()
    )

    print(
        "\nRefunded values:"
    )

    print(
        orders["refunded"]
        .value_counts()
    )

    print(
        "\n===========================================\n"
    )