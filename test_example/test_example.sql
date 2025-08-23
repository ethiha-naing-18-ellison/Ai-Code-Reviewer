-- SQL file with common issues

-- SELECT * without specific columns
SELECT * FROM users;

-- Magic numbers
SELECT * FROM orders WHERE amount > 1000;

-- String concatenation
SELECT first_name || ' ' || last_name AS full_name FROM users;

-- Missing LIMIT
SELECT * FROM products WHERE category = 'electronics';

-- Unquoted identifiers
INSERT INTO users VALUES (1, 'john', 'doe');
UPDATE users SET name = 'jane' WHERE id = 1;
DELETE FROM users WHERE id = 1;

-- Missing WHERE in DELETE/UPDATE
DELETE FROM logs;
UPDATE counters SET value = value + 1;

-- Unquoted string literals
SELECT * FROM users WHERE status = active;

-- Missing ORDER BY
SELECT * FROM products WHERE price > 100;

-- Missing indexes hint
SELECT u.name, p.title FROM users u JOIN posts p ON u.id = p.user_id;

-- Missing transaction control
INSERT INTO orders (user_id, amount) VALUES (1, 100);
UPDATE inventory SET quantity = quantity - 1 WHERE product_id = 1;
