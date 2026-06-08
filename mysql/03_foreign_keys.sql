USE ecommerce_src;

ALTER TABLE product
ADD CONSTRAINT fk_product_category
FOREIGN KEY (category_id)
REFERENCES category(category_id);

ALTER TABLE inventory
ADD CONSTRAINT fk_inventory_warehouse
FOREIGN KEY (warehouse_id)
REFERENCES warehouse(warehouse_id);

ALTER TABLE inventory
ADD CONSTRAINT fk_inventory_product
FOREIGN KEY (product_id)
REFERENCES product(product_id);

ALTER TABLE orders
ADD CONSTRAINT fk_orders_customer
FOREIGN KEY (customer_id)
REFERENCES customer(customer_id);

ALTER TABLE order_item
ADD CONSTRAINT fk_order_item_order
FOREIGN KEY (order_id)
REFERENCES orders(order_id);

ALTER TABLE order_item
ADD CONSTRAINT fk_order_item_product
FOREIGN KEY (product_id)
REFERENCES product(product_id);

ALTER TABLE payment
ADD CONSTRAINT fk_payment_order
FOREIGN KEY (order_id)
REFERENCES orders(order_id);

ALTER TABLE shipment
ADD CONSTRAINT fk_shipment_order
FOREIGN KEY (order_id)
REFERENCES orders(order_id);

ALTER TABLE shipment
ADD CONSTRAINT fk_shipment_delivery_partner
FOREIGN KEY (delivery_partner_id)
REFERENCES delivery_partner(delivery_partner_id);