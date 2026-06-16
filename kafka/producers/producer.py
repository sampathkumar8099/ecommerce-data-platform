from confluent_kafka import Producer
from pathlib import Path
import mysql.connector
import yaml
import os
import pandas as pd
import logging
from datetime import datetime
import json

from dotenv import load_dotenv

class Kafka_Producer():
    def __init__(self):

        
        logging.basicConfig(
            filename=f"producer_logs{datetime.now().strftime('%Y%m%d_%H%M%S')}.log",                  # Name of the file where logs are saved
            filemode='a',                        # 'a' to append logs, 'w' to overwrite each run
            format='%(asctime)s - %(levelname)s - %(message)s', # Log line structure
            datefmt='%Y-%m-%d %H:%M:%S',         # Timestamp style
            level=logging.INFO             # Lowest log level to capture
        )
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
    


    def read_config(self):
    # reads the client configuration from client.properties
    # and returns it as a key-value map
        config = {}
        with open(r"C:\Users\hp\Documents\ecommerce-data-platform\kafka\config\client.properties") as fh:
                for line in fh:
                    line = line.strip()
                    # Ignore empty lines and comments
                    if line and not line.startswith("#"):
                        # Split only on the first '=' found
                        if '=' in line:
                            parameter, value = line.split('=', 1)
                            # Use .strip() on BOTH sides to prevent hidden key spaces
                            config[parameter.strip()] = value.strip()
        return config
    
    def delivery_status(self, err, msg):
        if err:
            print(f"Message Delivery Failed {msg}")
            logging.error(f"Message Delivery Failed {msg}")
        else:
            logging.info(f"Message Delivered to {msg.topic()} with offest id {msg.offset()}")

    def kafka_prodcuer(self, producer):
        #table_name: topic_name

        topic_names = {
            "category":"category_topic",
            "customer":"customer_topic",
            "warehouse":"warehouse_topic",
            "delivery_partner":"delivery_partner_topic",
            "product":"product_topic",

            "inventory":"inventory_topic",

            "orders":"orders_topic",
            "order_item":"order_items_topic",
            "payment":"payments_topic",
            "shipment":"shipments_topic"
        }
        PRIMARY_KEYS = {

            "category": "category_id",

            "customer": "customer_id",

            "warehouse": "warehouse_id",

            "delivery_partner": "delivery_partner_id",

            "product": "product_id",

            "inventory": "inventory_id",

            "orders": "order_id",

            "order_item": "order_item_id",

            "payment": "payment_id",

            "shipment": "shipment_id"

        }
        for table, topic in topic_names.items():
             query = f"select * from {table}"
             df = pd.read_sql(sql=query, con=self.conn)
             df_json = df.to_dict(orient="records")
             for data in df_json:
                key = str(data[PRIMARY_KEYS[table]]).encode()
                value = str(data).encode()
                try: 
                    logging.info(f"Started publishing {table} -> {topic}")
                    producer.produce(topic, key=key, value=value, callback=self.delivery_status)
                    producer.poll(1)
                except Exception as e:
                    print(f"Failed producing record : {e}")
                    logging.info(f"Failed producing record : {e}")



        producer.flush()

    def main(self):
        kafka_config = self.read_config()
        producer = Producer(kafka_config)
        self.kafka_prodcuer(producer)



if __name__ == "__main__":

    producer = Kafka_Producer()

    producer.main()
            


                  
                  
             




