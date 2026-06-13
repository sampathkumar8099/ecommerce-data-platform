# Import all Genrator Functions
from generator_category import generate_categories
from generate_customer import generate_customers
from geneate_warehouse import generate_warehouses
from generate_deliverypartner import generate_deliverypartners
from generate_products import generate_products
from generator_inventory import generate_inventories
from generate_orders import generate_orders
from generate_order_items import generate_order_items
from generate_payments import generate_payments
from generate_shipments import generate_shipments
import yaml

with open(
    r"C:\Users\hp\Documents\ecommerce-data-platform\database\bin\config\config.yml",
    "r"
) as file:
    config = yaml.safe_load(file)

def get_cfg(table_name):
    return config["data_generation"][table_name]


for table_name, generator_func in [
    ("categories", generate_categories),
    ("customers", generate_customers),
    ("warehouses", generate_warehouses),
    ("delivery_partners", generate_deliverypartners),
    ("products", generate_products)
]:
    cfg = get_cfg(table_name)

    file_path = generator_func(
        start_id=cfg["start_id"],
        record_count=cfg["record_count"],
        file_prefix=cfg["file_prefix"],
        output_path=config["paths"]["incoming"]
    )

    print(f"Generated {file_path}")

for table_name, generator_func in [
    ("inventories", generate_inventories),
    ("orders", generate_orders),
    ("order_items", generate_order_items),
    ("payments", generate_payments),
    ("shipments", generate_shipments)
]:

    table_cfg = get_cfg(table_name)

    generated_file = generator_func(
        start_id=table_cfg["start_id"],
        record_count=table_cfg["record_count"],
        file_prefix=table_cfg["file_prefix"],
        output_path=config["paths"]["incoming"],
        cfg=config
    )

    print(f"Generated {generated_file} File")

