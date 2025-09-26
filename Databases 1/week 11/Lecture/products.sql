DROP TABLE IF EXISTS products;
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    stock_quantity INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO products (name, description, price, stock_quantity) VALUES
('Smartphone', 'High-end smartphone with 128GB storage', 699.99, 50),
('Laptop', 'Lightweight laptop with 16GB RAM and 512GB SSD', 1299.99, 30),
('Tablet', '10-inch tablet with 64GB storage', 299.99, 100),
('Headphones', 'Wireless headphones with noise cancellation', 199.99, 200),
('Smartwatch', 'Waterproof smartwatch with heart rate monitor', 149.99, 150),
('Camera', 'DSLR camera with 24MP sensor and lens kit', 999.99, 25),
('Gaming Console', 'Next-gen gaming console with 1TB storage', 499.99, 75),
('Keyboard', 'Mechanical keyboard with RGB lighting', 79.99, 300),
('Mouse', 'Wireless mouse with adjustable DPI', 39.99, 400),
('Monitor', '27-inch 4K monitor with HDR support', 399.99, 50);



PREPARE get_products_by_name (text) AS
SELECT * FROM products WHERE name = $1;

EXECUTE get_products_by_name('Mouse');
EXECUTE get_products_by_name('Laptop');
EXECUTE get_products_by_name('Tablet');