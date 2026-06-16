/*---------------------------------------------
Create AUdit Table to track the Files Loading into the Database
if there is any error it will provide you the error if the file is successfully loaded it will marked as True


--------------------------------------------*/

CREATE TABLE file_load_audit (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    file_name VARCHAR(255),
    table_name VARCHAR(100),
    row_count INT,
    load_status VARCHAR(30),
    error_message VARCHAR(1000),
    load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);