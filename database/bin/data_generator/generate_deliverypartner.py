from faker import Faker
import pandas as pd
from datetime import datetime
from pathlib import Path

fake = Faker()


def generate_deliverypartners(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str
):

    deliverypartner_details = []

    current_time = datetime.now()

    end_id = start_id + record_count - 1

    for delivery_partner_id in range(start_id, end_id + 1):

        delivery_partner = {
            "delivery_partner_id": delivery_partner_id,
            "partner_name": f"{fake.unique.company()} Delivery",
            "contact_number": fake.unique.phone_number()
        }

        deliverypartner_details.append(delivery_partner)

    df = pd.DataFrame(deliverypartner_details)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    file_path = Path(output_path) / file_name

    df.to_csv(file_path, index=False)

    print(f"Delivery Partner file generated successfully: {file_path}")

    return file_path