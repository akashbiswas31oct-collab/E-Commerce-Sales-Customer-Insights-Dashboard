import pandas as pd


# ---------------------------------------------------------
# Monthly Sales Analysis
# ---------------------------------------------------------

def monthly_sales_analysis(orders, months):
    """
    Calculate monthly sales performance.

    Parameters
    ----------
    orders : pandas.DataFrame
        Cleaned orders data.

    months : pandas.DataFrame
        Month mapping data.

    Returns
    -------
    pandas.DataFrame
        Monthly sales analysis.
    """

    # Make copies so original DataFrames are not modified
    orders = orders.copy()
    months = months.copy()

    # -----------------------------------------------------
    # Merge orders with month information
    # -----------------------------------------------------

    monthly_data = orders.merge(
        months,
        on="month_idx",
        how="left"
    )

    # -----------------------------------------------------
    # Create refunded and non-refunded datasets
    # -----------------------------------------------------

    valid_orders = monthly_data[
        monthly_data["refunded"] == False
    ].copy()

    refunded_orders = monthly_data[
        monthly_data["refunded"] == True
    ].copy()

    # -----------------------------------------------------
    # Monthly Revenue
    # -----------------------------------------------------

    monthly_revenue = (
        valid_orders
        .groupby("month_idx")["revenue"]
        .sum()
        .rename("net_revenue")
    )

    # -----------------------------------------------------
    # Monthly Orders
    # -----------------------------------------------------

    monthly_orders = (
        valid_orders
        .groupby("month_idx")["order_id"]
        .nunique()
        .rename("orders")
    )

    # -----------------------------------------------------
    # Monthly Customers
    # -----------------------------------------------------

    monthly_customers = (
        valid_orders
        .groupby("month_idx")["customer id"]
        .nunique()
        .rename("customers")
    )

    # -----------------------------------------------------
    # Monthly Units Sold
    # -----------------------------------------------------

    monthly_units = (
        valid_orders
        .groupby("month_idx")["quantity"]
        .sum()
        .rename("units_sold")
    )

    # -----------------------------------------------------
    # Monthly Refund Amount
    # -----------------------------------------------------

    monthly_refunds = (
        refunded_orders
        .groupby("month_idx")["revenue"]
        .sum()
        .rename("refund_amount")
    )

    # -----------------------------------------------------
    # Monthly Refunded Orders
    # -----------------------------------------------------

    monthly_refunded_orders = (
        refunded_orders
        .groupby("month_idx")["order_id"]
        .nunique()
        .rename("refunded_orders")
    )

    # -----------------------------------------------------
    # Combine all monthly metrics
    # -----------------------------------------------------

    result = pd.concat(
        [
            monthly_revenue,
            monthly_orders,
            monthly_customers,
            monthly_units,
            monthly_refunds,
            monthly_refunded_orders
        ],
        axis=1
    ).fillna(0)

    # -----------------------------------------------------
    # Average Order Value
    # -----------------------------------------------------

    result["aov"] = (
        result["net_revenue"]
        / result["orders"]
    )

    # -----------------------------------------------------
    # Refund Rate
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
    # Month-over-Month Revenue Growth
    # -----------------------------------------------------

    result["revenue_growth"] = (
        result["net_revenue"]
        .pct_change()
        * 100
    )

    # -----------------------------------------------------
    # Add month information
    # -----------------------------------------------------

    month_columns = [
        column
        for column in months.columns
        if column != "month_idx"
    ]

    if len(month_columns) > 0:

        result = result.reset_index()

        result = result.merge(
            months[
                ["month_idx"] + month_columns
            ],
            on="month_idx",
            how="left"
        )

    else:

        result = result.reset_index()

    # -----------------------------------------------------
    # Sort chronologically
    # -----------------------------------------------------

    result = result.sort_values(
        "month_idx"
    )

    return result


# ---------------------------------------------------------
# Find Best and Worst Months
# ---------------------------------------------------------

def get_best_worst_months(monthly_data):
    """
    Identify months with the highest and lowest
    net revenue.
    """

    best_month = monthly_data.loc[
        monthly_data["net_revenue"].idxmax()
    ]

    worst_month = monthly_data.loc[
        monthly_data["net_revenue"].idxmin()
    ]

    return best_month, worst_month


# ---------------------------------------------------------
# Run Analysis Directly
# ---------------------------------------------------------

if __name__ == "__main__":

    # Load data
    orders = pd.read_csv(
        "data/orders.csv"
    )

    months = pd.read_csv(
        "data/months.csv"
    )

    # Run monthly analysis
    monthly_data = monthly_sales_analysis(
        orders,
        months
    )

    # Display monthly results
    print(
        "\n========== MONTHLY SALES ANALYSIS ==========\n"
    )

    print(
        monthly_data.to_string(
            index=False
        )
    )

    # Get best and worst months
    best_month, worst_month = (
        get_best_worst_months(
            monthly_data
        )
    )

    print(
        "\n========== SALES SUMMARY ==========\n"
    )

    print(
        "Best Month:"
    )

    print(
        best_month.to_string()
    )

    print(
        "\nWorst Month:"
    )

    print(
        worst_month.to_string()
    )

    print(
        "\n====================================\n"
    )