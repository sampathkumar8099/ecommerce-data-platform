hello = [1,2,3,4]
EXPECTED_HEADERS = {

    "category": [
        "category_id",
        "category_name",
        "category_description",
        "created_date"
    ],

    "customer": [
        "customer_id",
        "first_name",
        "last_name",
        "email",
        "registration_date"
    ],

    "warehouse": [
        "warehouse_id",
        "warehouse_name",
        "city",
        "state",
        "created_date"
    ],

    "delivery_partner": [
        "delivery_partner_id",
        "partner_name",
        "contact_number"
    ],

    "product": [
        "product_id",
        "category_id",
        "product_name",
        "brand",
        "price",
        "created_date"
    ],

    "inventory": [
        "inventory_id",
        "warehouse_id",
        "product_id",
        "quantity_available",
        "last_updated"
    ],

    "orders": [
        "order_id",
        "customer_id",
        "order_status",
        "order_date",
        "total_amount"
    ],

    "order_item": [
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "unit_price"
    ],

    "payment": [
        "payment_id",
        "order_id",
        "payment_method",
        "payment_status",
        "payment_date",
        "amount"
    ],

    "shipment": [
        "shipment_id",
        "order_id",
        "delivery_partner_id",
        "shipment_status",
        "dispatch_date",
        "delivery_date"
    ]

}

MANDATORY_COLUMNS = {

    "category": [
        "category_id",
        "category_name"
    ],

    "customer": [
        "customer_id",
        "first_name",
        "last_name",
        "email"
    ],

    "warehouse": [
        "warehouse_id",
        "warehouse_name",
        "city",
        "state"
    ],

    "delivery_partner": [
        "delivery_partner_id",
        "partner_name"
    ],

    "product": [
        "product_id",
        "category_id",
        "product_name",
        "price"
    ],

    "inventory": [
        "inventory_id",
        "warehouse_id",
        "product_id",
        "quantity_available"
    ],

    "orders": [
        "order_id",
        "customer_id",
        "order_status",
        "order_date",
        "total_amount"
    ],

    "order_item": [
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "unit_price"
    ],

    "payment": [
        "payment_id",
        "order_id",
        "payment_method",
        "payment_status",
        "amount"
    ],

    "shipment": [
        "shipment_id",
        "order_id",
        "delivery_partner_id",
        "shipment_status"
    ]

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