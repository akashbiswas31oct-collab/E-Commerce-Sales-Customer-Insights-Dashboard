import pandas as pd


# ---------------------------------------------------------
# Product Performance Analysis
# ---------------------------------------------------------

def product_performance(orders, products):
    """
    Calculate product-level sales performance.

    Parameters
    ----------
    orders : pandas.DataFrame
        Cleaned orders data.

    products : pandas.DataFrame
        Product data.

    Returns
    -------
    pandas.DataFrame
        Product performance summary.
    """

    orders = orders.copy()
    products = products.copy()

    # -----------------------------------------------------
    # Separate valid and refunded orders
    # -----------------------------------------------------

    valid_orders = orders[
        orders["refunded"] == False
    ].copy()

    refunded_orders = orders[
        orders["refunded"] == True
    ].copy()

    # -----------------------------------------------------
    # Product sales
    # -----------------------------------------------------

    product_sales = (
        valid_orders
        .groupby("product_id")
        .agg(
            orders=("order_id", "nunique"),
            units_sold=("quantity", "sum"),
            revenue=("revenue", "sum")
        )
        .reset_index()
    )

    # -----------------------------------------------------
    # Product refunds
    # -----------------------------------------------------

    product_refunds = (
        refunded_orders
        .groupby("product_id")
        .agg(
            refunded_orders=("order_id", "nunique"),
            refund_amount=("revenue", "sum")
        )
        .reset_index()
    )

    # -----------------------------------------------------
    # Merge sales + refunds
    # -----------------------------------------------------

    result = product_sales.merge(
        product_refunds,
        on="product_id",
        how="left"
    )

    # Products without refunds
    result["refunded_orders"] = (
        result["refunded_orders"]
        .fillna(0)
    )

    result["refund_amount"] = (
        result["refund_amount"]
        .fillna(0)
    )

    # -----------------------------------------------------
    # Refund rate
    # -----------------------------------------------------

    result["refund_rate"] = (
        result["refunded_orders"]
        /
        (
            result["orders"]
            + result["refunded_orders"]
        )
        * 100
    )

    # -----------------------------------------------------
    # Merge product information
    # -----------------------------------------------------

    product_columns = [
        column
        for column in products.columns
        if column != "product_id"
    ]

    result = result.merge(
        products[
            ["product_id"] + product_columns
        ],
        on="product_id",
        how="left"
    )

    return result


# ---------------------------------------------------------
# Category Performance
# ---------------------------------------------------------

def category_performance(
    product_summary,
    products
):
    """
    Calculate category-level performance.
    """

    product_summary = product_summary.copy()

    category_summary = (
        product_summary
        .groupby("category")
        .agg(
            products=("product_id", "nunique"),
            orders=("orders", "sum"),
            units_sold=("units_sold", "sum"),
            revenue=("revenue", "sum"),
            refunded_orders=("refunded_orders", "sum"),
            refund_amount=("refund_amount", "sum")
        )
        .reset_index()
    )

    # Category refund rate
    category_summary["refund_rate"] = (
        category_summary["refunded_orders"]
        /
        (
            category_summary["orders"]
            + category_summary["refunded_orders"]
        )
        * 100
    )

    return category_summary


# ---------------------------------------------------------
# Top Products
# ---------------------------------------------------------

def get_top_products(
    product_summary,
    n=10
):
    """
    Get top products by revenue.
    """

    return (
        product_summary
        .sort_values(
            "revenue",
            ascending=False
        )
        .head(n)
    )


# ---------------------------------------------------------
# Top Products by Units
# ---------------------------------------------------------

def get_top_products_by_units(
    product_summary,
    n=10
):
    """
    Get top products by units sold.
    """

    return (
        product_summary
        .sort_values(
            "units_sold",
            ascending=False
        )
        .head(n)
    )


# ---------------------------------------------------------
# Highest Refund Products
# ---------------------------------------------------------

def get_highest_refund_products(
    product_summary,
    n=10
):
    """
    Get products with the highest refund rate.
    """

    return (
        product_summary
        .sort_values(
            "refund_rate",
            ascending=False
        )
        .head(n)
    )


# ---------------------------------------------------------
# Run Product Analysis
# ---------------------------------------------------------

if __name__ == "__main__":

    # Load data
    orders = pd.read_csv(
        "data/orders.csv"
    )

    products = pd.read_csv(
        "data/products.csv"
    )

    # -----------------------------------------------------
    # Product analysis
    # -----------------------------------------------------

    product_summary = product_performance(
        orders,
        products
    )

    # -----------------------------------------------------
    # Category analysis
    # -----------------------------------------------------

    category_summary = category_performance(
        product_summary,
        products
    )

    # -----------------------------------------------------
    # Display category results
    # -----------------------------------------------------

    print(
        "\n========== CATEGORY PERFORMANCE ==========\n"
    )

    print(
        category_summary.to_string(
            index=False
        )
    )

    # -----------------------------------------------------
    # Top products by revenue
    # -----------------------------------------------------

    print(
        "\n========== TOP 10 PRODUCTS BY REVENUE ==========\n"
    )

    top_revenue_products = get_top_products(
        product_summary,
        n=10
    )

    print(
        top_revenue_products[
            [
                "product_id",
                "product_name",
                "category",
                "orders",
                "units_sold",
                "revenue",
                "refund_rate"
            ]
        ].to_string(
            index=False
        )
    )

    # -----------------------------------------------------
    # Top products by units
    # -----------------------------------------------------

    print(
        "\n========== TOP 10 PRODUCTS BY UNITS ==========\n"
    )

    top_unit_products = get_top_products_by_units(
        product_summary,
        n=10
    )

    print(
        top_unit_products[
            [
                "product_id",
                "product_name",
                "category",
                "units_sold",
                "revenue"
            ]
        ].to_string(
            index=False
        )
    )

    # -----------------------------------------------------
    # Highest refund-rate products
    # -----------------------------------------------------

    print(
        "\n========== HIGHEST REFUND-RATE PRODUCTS ==========\n"
    )

    highest_refund_products = (
        get_highest_refund_products(
            product_summary,
            n=10
        )
    )

    print(
        highest_refund_products[
            [
                "product_id",
                "product_name",
                "category",
                "orders",
                "refunded_orders",
                "refund_rate",
                "refund_amount"
            ]
        ].to_string(
            index=False
        )
    )

    print(
        "\n===============================================\n"
    )