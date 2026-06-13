from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path
import random

fake = Faker()


def generate_inventories(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str,
        cfg: dict
):

    inventory_details = []

    current_time = datetime.now()

    warehouse_start_id = cfg["data_generation"]["warehouses"]["start_id"]

    warehouse_end_id = (
        warehouse_start_id
        + cfg["data_generation"]["warehouses"]["record_count"]
        - 1
    )

    product_start_id = cfg["data_generation"]["products"]["start_id"]

    product_end_id = (
        product_start_id
        + cfg["data_generation"]["products"]["record_count"]
        - 1
    )

    used_pairs = set()

    while len(used_pairs) < record_count:

        warehouse_id = random.randint(
            warehouse_start_id,
            warehouse_end_id
        )

        product_id = random.randint(
            product_start_id,
            product_end_id
        )

        used_pairs.add((warehouse_id, product_id))

    for inventory_id, (warehouse_id, product_id) in enumerate(
            used_pairs,
            start=start_id
    ):

        inventory = {
            "inventory_id": inventory_id,
            "warehouse_id": warehouse_id,
            "product_id": product_id,
            "quantity_available": random.randint(0, 300),
            "last_updated": fake.date_time_between(
                start_date="-2y",
                end_date="now"
            )
        }

        inventory_details.append(inventory)

    df = pd.DataFrame(inventory_details)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Inventory file generated successfully: {file_path}")

    return file_path