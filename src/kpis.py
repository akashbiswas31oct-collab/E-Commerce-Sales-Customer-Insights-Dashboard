import pandas as pd


def calculate_kpis(orders):
    """
    Calculate the main business KPIs for the e-commerce dataset.

    Parameters
    ----------
    orders : pandas.DataFrame
        Orders dataset.

    Returns
    -------
    dict
        Dictionary containing calculated business KPIs.
    """

    # ---------------------------------------------------------
    # 1. Separate refunded and non-refunded orders
    # ---------------------------------------------------------

    valid_orders = orders[orders["refunded"] == False].copy()

    refunded_orders = orders[orders["refunded"] == True].copy()


    # ---------------------------------------------------------
    # 2. Revenue KPIs
    # ---------------------------------------------------------

    gross_revenue = orders["revenue"].sum()

    refund_amount = refunded_orders["revenue"].sum()

    net_revenue = valid_orders["revenue"].sum()


    # ---------------------------------------------------------
    # 3. Order KPIs
    # ---------------------------------------------------------

    total_orders = orders["order_id"].nunique()

    non_refunded_orders = valid_orders["order_id"].nunique()


    # ---------------------------------------------------------
    # 4. Customer KPIs
    # ---------------------------------------------------------

    total_customers = orders["customer id"].nunique()


    # Count orders made by each customer
    customer_orders = (
        valid_orders
        .groupby("customer id")
        .size()
    )

    # Customers who made more than one purchase
    repeat_customers = (
        customer_orders > 1
    ).sum()

    # Repeat customer rate
    repeat_customer_rate = (
        repeat_customers / total_customers * 100
    )


    # ---------------------------------------------------------
    # 5. Product / Quantity KPI
    # ---------------------------------------------------------

    units_sold = valid_orders["quantity"].sum()


    # ---------------------------------------------------------
    # 6. Average Order Value (AOV)
    # ---------------------------------------------------------

    if non_refunded_orders > 0:
        average_order_value = (
            net_revenue / non_refunded_orders
        )
    else:
        average_order_value = 0


    # ---------------------------------------------------------
    # 7. Refund Rate
    # ---------------------------------------------------------

    if total_orders > 0:
        refund_rate = (
            len(refunded_orders) / total_orders * 100
        )
    else:
        refund_rate = 0


    # ---------------------------------------------------------
    # 8. Return all KPIs
    # ---------------------------------------------------------

    return {
        "gross_revenue": gross_revenue,
        "refund_amount": refund_amount,
        "net_revenue": net_revenue,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "units_sold": units_sold,
        "average_order_value": average_order_value,
        "refund_rate": refund_rate,
        "repeat_customers": repeat_customers,
        "repeat_customer_rate": repeat_customer_rate
    }


# -------------------------------------------------------------
# Run directly for testing
# -------------------------------------------------------------

if __name__ == "__main__":

    # Load orders dataset
    orders = pd.read_csv("data/orders.csv")

    # Calculate KPIs
    kpis = calculate_kpis(orders)

    # Display results
    print("\n========== E-COMMERCE BUSINESS KPIs ==========\n")

    print(f"Gross Revenue        : ₹{kpis['gross_revenue']:,.2f}")
    print(f"Refund Amount        : ₹{kpis['refund_amount']:,.2f}")
    print(f"Net Revenue          : ₹{kpis['net_revenue']:,.2f}")

    print(f"Total Orders         : {kpis['total_orders']:,}")
    print(f"Total Customers      : {kpis['total_customers']:,}")
    print(f"Units Sold           : {kpis['units_sold']:,}")

    print(
        f"Average Order Value : "
        f"₹{kpis['average_order_value']:,.2f}"
    )

    print(
        f"Refund Rate          : "
        f"{kpis['refund_rate']:.2f}%"
    )

    print(
        f"Repeat Customers     : "
        f"{kpis['repeat_customers']:,}"
    )

    print(
        f"Repeat Customer Rate : "
        f"{kpis['repeat_customer_rate']:.2f}%"
    )

    print("\n==============================================\n")