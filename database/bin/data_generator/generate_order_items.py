from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random
import glob

fake = Faker()


def generate_order_items(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str,
        cfg: dict
):

    orderitem_details = []

    current_time = datetime.now()

    orders_start_id = cfg["data_generation"]["orders"]["start_id"]

    orders_end_id = (
        orders_start_id
        + cfg["data_generation"]["orders"]["record_count"]
        - 1
    )

    product_start_id = cfg["data_generation"]["products"]["start_id"]

    product_end_id = (
        product_start_id
        + cfg["data_generation"]["products"]["record_count"]
        - 1
    )

    end_id = start_id + record_count - 1

    # =========================
    # Read Latest Products File
    # =========================

    incoming_path = cfg["paths"]["incoming"]

    product_pattern = str(
        Path(incoming_path) /
        "products_*.csv"
    )

    matching_product_files = glob.glob(product_pattern)

    if not matching_product_files:
        raise FileNotFoundError(
            "No products file found."
        )

    latest_product_file = max(
        matching_product_files,
        key=lambda x: Path(x).stat().st_mtime
    )

    df_products = pd.read_csv(latest_product_file)

    # =========================
    # Generate Order Items
    # =========================

    for order_item_id in range(start_id, end_id + 1):

        order_id = random.randint(
            orders_start_id,
            orders_end_id
        )

        product_id = random.randint(
            product_start_id,
            product_end_id
        )

        quantity = random.randint(1, 10)

        unit_price = float(df_products.loc[
            df_products["product_id"] == product_id,
            "price"
        ].iloc[0])

        

        orderitem_detail = {
            "order_item_id": order_item_id,
            "order_id": order_id,
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price,
        }

        orderitem_details.append(orderitem_detail)

    df_order_items = pd.DataFrame(orderitem_details)

    # =========================
    # Save Order Items File
    # =========================

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df_order_items.to_csv(
        file_path,
        index=False
    )

    print(
        f"Order Items file generated successfully: {file_path}"
    )

    # =========================
    # Read Latest Orders File
    # =========================
    df_order_items["line_total"] = df_order_items["quantity"] * df_order_items["unit_price"]

    orders_pattern = str(
        Path(incoming_path) /
        "orders_*.csv"
    )

    matching_order_files = glob.glob(
        orders_pattern
    )

    if not matching_order_files:
        raise FileNotFoundError(
            "No orders file found."
        )

    latest_orders_file = max(
        matching_order_files,
        key=lambda x: Path(x).stat().st_mtime
    )

    df_orders = pd.read_csv(
        latest_orders_file
    )

    # =========================
    # Update Total Amount
    # =========================

    order_totals = (
        df_order_items
        .groupby("order_id")["line_total"]
        .sum()
    )

    df_orders["total_amount"] = (
        df_orders["order_id"]
        .map(order_totals)
        .fillna(0)
    )

    # =========================
    # Save Updated Orders File
    # =========================

    df_orders.to_csv(
        latest_orders_file,
        index=False
    )

    print(
        f"Orders file updated successfully: {latest_orders_file}"
    )

    return file_path