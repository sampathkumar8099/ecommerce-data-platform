from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path

fake = Faker()


def generate_warehouses(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str
):

    warehouse_details = []

    current_time = datetime.now()

    end_id = start_id + record_count - 1

    for warehouse_id in range(start_id, end_id + 1):

        warehouse = {
            "warehouse_id": warehouse_id,
            "warehouse_name": f"{fake.unique.company()} Distribution Center",
            "city": fake.city(),
            "state": fake.state(),
            "created_date": fake.date_time_between(
                start_date="-2y",
                end_date="now"
            )
        }

        warehouse_details.append(warehouse)

    df = pd.DataFrame(warehouse_details)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Warehouse file generated successfully: {file_path}")

    return file_path