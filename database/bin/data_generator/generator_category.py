import pandas as pd
from datetime import datetime
from pathlib import Path


def generate_categories(
        start_id: int,
        record_count: int,
        file_prefix: str,
        output_path: str
):

    categories = [
        ("Electronics", "Electronic devices and accessories"),
        ("Fashion", "Clothing and apparel products"),
        ("Books", "Books and educational materials"),
        ("Sports", "Sports and fitness products"),
        ("Home", "Home and kitchen essentials"),
        ("Beauty", "Beauty and personal care products"),
        ("Toys", "Toys and games"),
        ("Automotive", "Automobile accessories"),
        ("Groceries", "Daily grocery products"),
        ("Health", "Healthcare and wellness products")
    ]

    current_time = datetime.now()

    data = []

    end_id = start_id + record_count - 1

    for category_id in range(start_id, end_id + 1):

        category_index = (category_id - start_id) % len(categories)

        category = categories[category_index]

        data.append(
            {
                "category_id": category_id,
                "category_name": category[0],
                "category_description": category[1],
                "created_date": current_time
            }
        )

    df = pd.DataFrame(data)

    timestamp = current_time.strftime("%Y%m%d_%H%M%S")

    file_name = f"{file_prefix}_{timestamp}.csv"

    full_path = Path(output_path) / file_name

    df.to_csv(full_path, index=False)

    print(f"Category file generated successfully: {full_path}")

    return full_path