CREATE TABLE sales_territories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    region_name VARCHAR(100),
    latitude DECIMAL(10, 6),
    longitude DECIMAL(10, 6),
    sales_amount DECIMAL(15, 2),
    growth_percentage DECIMAL(5, 2),
    sale_date DATE
);

-- Note: In a real deployment, you would load data using:
-- LOAD DATA INFILE '/path/to/sales_data.csv'
-- INTO TABLE sales_territories
-- FIELDS TERMINATED BY ','
-- ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 ROWS;
