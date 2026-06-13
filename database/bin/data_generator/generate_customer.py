from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path

fake = Faker()


def generate_customers(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str
):

    customers = []

    current_time = datetime.now()

    end_id = start_id + record_count - 1

    for customer_id in range(start_id, end_id + 1):

        customer = {
            "customer_id": customer_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.unique.email(),
            "registration_date": fake.date_time_between(
                start_date="-2y",
                end_date="now"
            )
        }

        customers.append(customer)

    df = pd.DataFrame(customers)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Customer file generated successfully: {file_path}")

    return file_path