from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random
import glob

fake = Faker()


def generate_shipments(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str,
        cfg: dict
):

    shipment_details = []

    current_time = datetime.now()

    SHIPMENT_STATUS_DICT = {
        "Confirmed": "Packed",
        "Shipped": "In Transit",
        "Delivered": "Delivered"
    }

    delivery_partner_start_id = (
        cfg["data_generation"]["delivery_partners"]["start_id"]
    )

    delivery_partner_end_id = (
        delivery_partner_start_id
        + cfg["data_generation"]["delivery_partners"]["record_count"]
        - 1
    )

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

    # Convert order_date column
    df_orders["order_date"] = pd.to_datetime(
        df_orders["order_date"]
    )

    # =========================
    # Generate Shipments
    # =========================

    for shipment_id, order_id in enumerate(
            df_orders["order_id"],
            start=start_id
    ):

        order_row = df_orders.loc[
            df_orders["order_id"] == order_id
        ].iloc[0]

        if order_row["order_status"] not in (
            "Confirmed",
            "Shipped",
            "Delivered"
        ):
            continue

        delivery_partner_id = random.randint(
            delivery_partner_start_id,
            delivery_partner_end_id
        )

        shipment_status = SHIPMENT_STATUS_DICT[
            order_row["order_status"]
        ]

        dispatch_date = fake.date_between(
            start_date=order_row["order_date"],
            end_date="+1w"
        )

        delivery_date = fake.date_between(
            start_date=dispatch_date,
            end_date="+5w"
        )

        shipment_detail = {
            "shipment_id": shipment_id,
            "order_id": order_id,
            "delivery_partner_id": delivery_partner_id,
            "shipment_status": shipment_status,
            "dispatch_date": dispatch_date,
            "delivery_date": delivery_date
        }

        shipment_details.append(
            shipment_detail
        )

    df_shipments = pd.DataFrame(
        shipment_details
    )

    # =========================
    # Save Shipments File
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

    df_shipments.to_csv(
        file_path,
        index=False
    )

    print(
        f"Shipments file generated successfully: {file_path}"
    )

    return file_path