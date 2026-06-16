import pandas as pd
import yaml
import glob
import shutil
from pathlib import Path
import mysql.connector
from datetime import datetime

from dotenv import load_dotenv
import os


class MySQLLoader:

    def __init__(self):

        load_dotenv()

        with open(
            r"C:\Users\hp\Documents\ecommerce-data-platform\database\bin\config\config.yml",
            "r"
        ) as file:

            self.cfg = yaml.safe_load(file)

        self.conn = mysql.connector.connect(
            host=self.cfg["database"]["host"],
            port=self.cfg["database"]["port"],
            database=self.cfg["database"]["database"],
            user=self.cfg["database"]["user"],
            password=os.getenv("DB_PASSWORD")
        )

    def load_table(
        self,
        table_name,
        file_prefix
    ):

        incoming_path = self.cfg["paths"]["incoming"]

        processed_path = self.cfg["paths"]["processed"]

        rejected_path = self.cfg["paths"]["rejected"]

        file_pattern = str(
            Path(incoming_path) /
            f"{file_prefix}_*.csv"
        )

        matching_files = glob.glob(
            file_pattern
        )

        if not matching_files:

            print(
                f"No file found for {table_name}"
            )

            return

        latest_file = max(
            matching_files,
            key=lambda x: Path(x).stat().st_mtime
        )

        try:

            df = pd.read_csv(
                latest_file
            )

            cursor = self.conn.cursor()

            columns = ",".join(
                df.columns
            )

            placeholders = ",".join(
                ["%s"] * len(df.columns)
            )

            insert_query = f"""
            INSERT INTO {table_name}
            ({columns})
            VALUES ({placeholders})
            """

            data = [
                        tuple(row)
                        for row in df.itertuples(index=False, name=None)
                    ]
            
            cursor.executemany(
                insert_query,
                data
            )
            audit_data = (latest_file,table_name, len(df),"Success",None, datetime.now())
            insert_audit_query = f''' 
                                insert into file_load_audit (file_name, table_name, row_count, load_status, error_message, load_timestamp)
                                values(%s, %s, %s, %s, %s, %s)
'''
            cursor.execute(insert_audit_query,audit_data)
            
            self.conn.commit()

            shutil.move(
                latest_file,
                Path(processed_path) /
                Path(latest_file).name
            )

            print(
                f"{table_name} loaded successfully"
            )

        except Exception as e:
            audit_data = (latest_file,table_name, len(df),"Failed",str(e), datetime.now())
            insert_audit_query = f''' 
                                insert into file_load_audit (file_name, table_name, row_count, load_status, error_message, load_timestamp)
                                values(%s, %s, %s, %s, %s, %s)
'''
            cursor.execute(insert_audit_query,audit_data)
            shutil.move(
                latest_file,
                Path(rejected_path) /
                Path(latest_file).name
            )
            self.conn.commit()

            print(
                f"{table_name} failed : {e}"
            )

    def run(self):  

        tables = [

            ("category", "categories"),
            ("customer", "customers"),
            ("warehouse", "warehouses"),
            ("delivery_partner", "delivery_partners"),
            ("product", "products"),
            ("inventory", "inventories"),
            ("orders", "orders"),
            ("order_item", "order_items"),
            ("payment", "payments"),
            ("shipment", "shipments")

        ]

        for table_name, file_prefix in tables:

            self.load_table(
                table_name,
                file_prefix
            )

        self.conn.close()


if __name__ == "__main__":

    loader = MySQLLoader()

    loader.run()