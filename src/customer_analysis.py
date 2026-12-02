import pandas as pd


# ---------------------------------------------------------
# Customer Purchase Summary
# ---------------------------------------------------------

def customer_purchase_summary(orders, customers):
    """
    Create a customer-level purchase summary.

    Only non-refunded orders are used for realized revenue.

    Parameters
    ----------
    orders : pandas.DataFrame
        Cleaned orders data.

    customers : pandas.DataFrame
        Customer data.

    Returns
    -------
    pandas.DataFrame
        Customer-level analysis.
    """

    orders = orders.copy()
    customers = customers.copy()

    # -----------------------------------------------------
    # Use only non-refunded orders
    # -----------------------------------------------------

    valid_orders = orders[
        orders["refunded"] == False
    ].copy()

    # -----------------------------------------------------
    # Aggregate purchase behavior by customer
    # -----------------------------------------------------

    customer_summary = (
        valid_orders
        .groupby("customer_id")
        .agg(
            orders=("order_id", "nunique"),
            total_units=("quantity", "sum"),
            total_revenue=("revenue", "sum"),
            average_order_value=("revenue", "mean")
        )
        .reset_index()
    )

    # -----------------------------------------------------
    # Number of customers who have placed valid orders
    # -----------------------------------------------------

    customer_summary["customer_type"] = (
        customer_summary["orders"]
        .apply(
            lambda x:
            "Repeat Customer"
            if x > 1
            else "One-Time Customer"
        )
    )

    # -----------------------------------------------------
    # Merge customer information
    # -----------------------------------------------------

    customer_columns = [
        column
        for column in customers.columns
        if column != "customer_id"
    ]

    customer_summary = customer_summary.merge(
        customers[
            ["customer_id"] + customer_columns
        ],
        on="customer_id",
        how="left"
    )

    return customer_summary


# ---------------------------------------------------------
# Customer Segmentation
# ---------------------------------------------------------

def segment_customers(customer_summary):
    """
    Segment customers according to their total revenue.

    Segments:
        Low Value
        Medium Value
        High Value
    """

    customer_summary = customer_summary.copy()

    # Calculate revenue percentiles
    low_threshold = (
        customer_summary["total_revenue"]
        .quantile(0.33)
    )

    high_threshold = (
        customer_summary["total_revenue"]
        .quantile(0.67)
    )

    def assign_segment(revenue):

        if revenue <= low_threshold:
            return "Low Value"

        elif revenue <= high_threshold:
            return "Medium Value"

        else:
            return "High Value"

    customer_summary["customer_segment"] = (
        customer_summary["total_revenue"]
        .apply(assign_segment)
    )

    return customer_summary


# ---------------------------------------------------------
# Customer KPI Summary
# ---------------------------------------------------------

def customer_kpis(customer_summary):
    """
    Calculate customer-level KPIs.
    """

    total_customers = len(customer_summary)

    repeat_customers = (
        customer_summary["orders"] > 1
    ).sum()

    one_time_customers = (
        customer_summary["orders"] == 1
    ).sum()

    total_revenue = (
        customer_summary["total_revenue"]
        .sum()
    )

    repeat_revenue = (
        customer_summary.loc[
            customer_summary["orders"] > 1,
            "total_revenue"
        ].sum()
    )

    repeat_customer_rate = (
        repeat_customers
        / total_customers
        * 100
    )

    repeat_revenue_share = (
        repeat_revenue
        / total_revenue
        * 100
    )

    average_customer_revenue = (
        total_revenue
        / total_customers
    )

    return {
        "total_customers": total_customers,
        "repeat_customers": repeat_customers,
        "one_time_customers": one_time_customers,
        "repeat_customer_rate": repeat_customer_rate,
        "total_customer_revenue": total_revenue,
        "repeat_customer_revenue": repeat_revenue,
        "repeat_revenue_share": repeat_revenue_share,
        "average_customer_revenue": average_customer_revenue
    }


# ---------------------------------------------------------
# Top Customers
# ---------------------------------------------------------

def get_top_customers(
    customer_summary,
    n=10
):
    """
    Return the top N customers by revenue.
    """

    return (
        customer_summary
        .sort_values(
            "total_revenue",
            ascending=False
        )
        .head(n)
    )


# ---------------------------------------------------------
# Run Customer Analysis
# ---------------------------------------------------------

if __name__ == "__main__":

    # Load data
    orders = pd.read_csv(
        "data/orders.csv"
    )

    customers = pd.read_csv(
        "data/customers.csv"
    )

    # Create customer summary
    customer_summary = customer_purchase_summary(
        orders,
        customers
    )

    # Segment customers
    customer_summary = segment_customers(
        customer_summary
    )

    # Calculate customer KPIs
    kpis = customer_kpis(
        customer_summary
    )

    # -----------------------------------------------------
    # Display KPIs
    # -----------------------------------------------------

    print(
        "\n========== CUSTOMER ANALYSIS ==========\n"
    )

    print(
        f"Total Customers          : "
        f"{kpis['total_customers']:,}"
    )

    print(
        f"Repeat Customers         : "
        f"{kpis['repeat_customers']:,}"
    )

    print(
        f"One-Time Customers       : "
        f"{kpis['one_time_customers']:,}"
    )

    print(
        f"Repeat Customer Rate     : "
        f"{kpis['repeat_customer_rate']:.2f}%"
    )

    print(
        f"Total Customer Revenue   : "
        f"₹{kpis['total_customer_revenue']:,.2f}"
    )

    print(
        f"Repeat Customer Revenue  : "
        f"₹{kpis['repeat_customer_revenue']:,.2f}"
    )

    print(
        f"Repeat Revenue Share     : "
        f"{kpis['repeat_revenue_share']:.2f}%"
    )

    print(
        f"Average Customer Revenue : "
        f"₹{kpis['average_customer_revenue']:,.2f}"
    )

    # -----------------------------------------------------
    # Customer Segments
    # -----------------------------------------------------

    print(
        "\n========== CUSTOMER SEGMENTS ==========\n"
    )

    segment_summary = (
        customer_summary
        .groupby("customer_segment")
        .agg(
            customers=("customer_id", "count"),
            revenue=("total_revenue", "sum"),
            orders=("orders", "sum")
        )
        .reset_index()
    )

    print(
        segment_summary.to_string(
            index=False
        )
    )

    # -----------------------------------------------------
    # Top Customers
    # -----------------------------------------------------

    print(
        "\n========== TOP 10 CUSTOMERS ==========\n"
    )

    top_customers = get_top_customers(
        customer_summary,
        n=10
    )

    print(
        top_customers[
            [
                "customer_id",
                "orders",
                "total_units",
                "total_revenue",
                "average_order_value",
                "customer_type",
                "customer_segment"
            ]
        ].to_string(
            index=False
        )
    )

    print(
        "\n=======================================\n"
    )