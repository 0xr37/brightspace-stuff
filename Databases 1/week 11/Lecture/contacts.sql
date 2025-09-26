
DROP TABLE IF EXISTS contacts;

CREATE TABLE contacts (
    contact_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    email VARCHAR(100) UNIQUE,
    phone_number VARCHAR(15) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


DO $$
DECLARE
    i INT;
BEGIN
    FOR i IN 1..2000 LOOP
        INSERT INTO contacts (first_name, last_name, email, phone_number)
        VALUES (
            'First' || i, 
            'Last' || i, 
            'user' || i || '@example.com', 
            '123-456-' || LPAD(i::TEXT, 4, '0')
        );
    END LOOP;
END $$;


--SELECT * FROM contacts;

--evaluating efficiency when retrieving through last name
EXPLAIN ANALYZE
SELECT * FROM contacts WHERE last_name = 'Last25';


--evaluating efficiency when retrieving through id
EXPLAIN ANALYZE
SELECT * FROM contacts WHERE contact_id = 25;

-- evaluating the efficiency of retrieving through last name when an index is added
CREATE INDEX idx_last_name ON contacts(last_name);

EXPLAIN ANALYZE
SELECT * FROM contacts WHERE last_name = 'Last25';

--check the table size
SELECT pg_size_pretty(pg_relation_size('contacts')) AS table_size;

--check the index size
SELECT pg_size_pretty(pg_relation_size('idx_last_name')) AS index_size;

--check the total space taken
SELECT pg_size_pretty(pg_total_relation_size('contacts')) AS total_size;


