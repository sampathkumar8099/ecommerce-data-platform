from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random

fake = Faker()


def generate_orders(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str,
        cfg: dict
):

    order_details = []

    current_time = datetime.now()

    cust_start_id = cfg["data_generation"]["customers"]["start_id"]

    cust_end_id = (
        cust_start_id
        + cfg["data_generation"]["customers"]["record_count"]
        - 1
    )

    ORDER_STATUS = (
        "Pending",
        "Confirmed",
        "Shipped",
        "Delivered",
        "Cancelled"
    )

    end_id = start_id + record_count - 1

    for order_id in range(start_id, end_id + 1):

        order_detail = {
            "order_id": order_id,

            "customer_id": random.randint(
                cust_start_id,
                cust_end_id
            ),

            "order_status": random.choices(
                ORDER_STATUS,
                weights=[5, 10, 15, 65, 5],
                k=1
            )[0],

            "order_date": fake.date_time_between(
                start_date="-2y",
                end_date="now"
            ),

            "total_amount": 0.00
        }

        order_details.append(order_detail)

    df = pd.DataFrame(order_details)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Orders file generated successfully: {file_path}")

    return file_path