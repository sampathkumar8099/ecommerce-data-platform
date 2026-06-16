import pandas as pd
import yaml
import glob
import shutil
from pathlib import Path
import mysql.connector
from datetime import datetime
import sys
import os

from constant import EXPECTED_HEADERS, MANDATORY_COLUMNS, PRIMARY_KEYS



from dotenv import load_dotenv
import os

class Validator():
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

    def header_validation(self, df, table_name):
        if list(df.columns)!=EXPECTED_HEADERS[table_name]:
            raise ValueError(
        f"Header Validation Failed for {table_name}"
    )
        else:
            print("Header Validation Passed")
    


    def validate_mandatory_fields(
            self,
            df,
            table_name
    ):

        mandatory_columns = MANDATORY_COLUMNS[
            table_name
        ]

        for column in mandatory_columns:

            if df[column].isnull().any():

                null_count = (
                    df[column]
                    .isnull()
                    .sum()
                )

                raise ValueError(
                    f"Mandatory Field Validation Failed. "
                    f"Column '{column}' contains "
                    f"{null_count} null values."
                )

        print(
            f"Mandatory Field Validation Passed "
            f"for {table_name}"
        )



    def validate_duplicate_pk_db(
            self,
            df,
            table_name
    ):

        cursor = self.conn.cursor()

        pk_column = PRIMARY_KEYS[
            table_name
        ]

        sql = f"""
        SELECT DISTINCT {pk_column}
        FROM {table_name}
        """

        cursor.execute(sql)

        db_pks = {
            row[0]
            for row in cursor.fetchall()
        }

        file_pks = set(
            df[pk_column]
        )

        duplicate_pks = (
            file_pks.intersection(
                db_pks
            )
        )

        if duplicate_pks:

            raise ValueError(
                f"Duplicate Primary Key Validation Failed. "
                f"Found {len(duplicate_pks)} existing "
                f"primary keys in database. "
                f"Sample Keys: "
                f"{list(duplicate_pks)[:10]}"
            )

        print(
            f"Duplicate Primary Key Validation Passed "
            f"for {table_name}"
        )

    def validate_duplicate_pk_file(
        self,
        df,
        table_name
):

        pk_column = PRIMARY_KEYS[
            table_name
        ]

        duplicate_count = (
            df[pk_column]
            .duplicated()
            .sum()
        )

        if duplicate_count > 0:

            raise ValueError(
                f"Duplicate Primary Key Validation Failed. "
                f"Found {duplicate_count} duplicate "
                f"primary keys in file."
            )

        print(
            f"Duplicate Primary Key File Validation Passed "
            f"for {table_name}"
        )
    def validate_file(
        self,
        table_name,
        file_prefix
    ):

        incoming_path = self.cfg["paths"]["incoming"]

        validation_failed = self.cfg["paths"]["validation_failed"]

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
            #Header_Validation
            self.header_validation(df, table_name)
            #Mandatory Field Validation 
            self.validate_mandatory_fields(df, table_name)
            #pk Validation db vs file
            self.validate_duplicate_pk_db(df, table_name)
            #pk Validation file
            self.validate_duplicate_pk_file(df, table_name)

        except Exception as e:
            print(
                f"{table_name} failed : {e}"
            )
            shutil.move(
                latest_file,
                Path(validation_failed) /
                Path(latest_file).name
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

            self.validate_file(
                table_name,
                file_prefix
            )

        self.conn.close()

            
if __name__ == "__main__":

    validator = Validator()

    validator.run()


            


