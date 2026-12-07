CREATE DATABASE IF NOT EXISTS product_price_analysis
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE product_price_analysis;

CREATE TABLE IF NOT EXISTS stores (
    store_id INT AUTO_INCREMENT PRIMARY KEY,
    store_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    UNIQUE KEY uq_store_city (store_name, city)
);

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    unit VARCHAR(50) NOT NULL,
    UNIQUE KEY uq_product_unit (product_name, unit)
);

CREATE TABLE IF NOT EXISTS price_observations (
    observation_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    store_id INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    observed_at DATETIME NOT NULL,
    in_stock BOOLEAN,
    source VARCHAR(255),

    CONSTRAINT chk_price_positive CHECK (price > 0),

    CONSTRAINT fk_observation_product
        FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    CONSTRAINT fk_observation_store
        FOREIGN KEY (store_id)
        REFERENCES stores(store_id),

    INDEX idx_observation_date (observed_at),
    INDEX idx_product_store_date (product_id, store_id, observed_at)
);