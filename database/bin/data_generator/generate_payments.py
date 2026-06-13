from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random
import glob

fake = Faker()


def generate_payments(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str,
        cfg: dict
):

    payment_details = []

    current_time = datetime.now()

    PAYMENT_METHODS = (
        "Card",
        "UPI",
        "GiftCard"
    )

    payment_status_dict = {
        "Pending": "Pending",
        "Confirmed": "Confirmed",
        "Shipped": "Confirmed",
        "Delivered": "Confirmed",
        "Cancelled": "Cancelled"
    }

    # =========================
    # Load Latest Orders File
    # =========================

    incoming_path = cfg["paths"]["incoming"]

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
    # Generate Payments
    # =========================

    for payment_id, order_id in enumerate(
            df_orders["order_id"],
            start=start_id
    ):

        order_row = df_orders.loc[
            df_orders["order_id"] == order_id
        ].iloc[0]

        payment_method = random.choices(
            PAYMENT_METHODS,
            weights=[35, 45, 20],
            k=1
        )[0]

        payment_status = payment_status_dict[
            order_row["order_status"]
        ]

        payment_date = order_row["order_date"]

        amount = order_row["total_amount"]

        payment_detail = {
            "payment_id": payment_id,
            "order_id": order_id,
            "payment_method": payment_method,
            "payment_status": payment_status,
            "payment_date": payment_date,
            "amount": amount
        }

        payment_details.append(
            payment_detail
        )

    df_payments = pd.DataFrame(
        payment_details
    )

    # =========================
    # Save Payments File
    # =========================

    timestamp = current_time.strftime(
        "%Y%m%d_%H%M%S"
    )

    file_name = (
        f"{file_prefix}_{timestamp}.csv"
    )

    file_path = (
        Path(output_path) / file_name
    )

    df_payments.to_csv(
        file_path,
        index=False
    )

    print(
        f"Payments file generated successfully: {file_path}"
    )

    return file_path

