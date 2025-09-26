-- Create accounts table
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    balance NUMERIC(10, 2) NOT NULL
);

-- Insert initial data
INSERT INTO accounts (name, balance) VALUES
('Alice', 1000.00),
('Bob', 500.00);

-- Start the transaction
BEGIN;

-- Deduct €200 from Alice's account
UPDATE accounts
SET balance = balance - 200
WHERE name = 'Alice';

-- Check if Alice's balance goes below zero
DO $$
DECLARE
    alice_balance NUMERIC(10, 2);
BEGIN
    -- Get Alice's current balance
    SELECT balance INTO alice_balance FROM accounts WHERE name = 'Alice';

    -- If balance is zero or negative, issue a notice and rollback
    IF alice_balance <= 0 THEN
        RAISE NOTICE 'Balance is zero or negative. Rolling back transaction.';
        ROLLBACK;
        RETURN;
    END IF;
END;
$$;

-- Add €200 to Bob's account
UPDATE accounts
SET balance = balance + 200
WHERE name = 'Bob';

-- Commit the transaction
COMMIT;

SELECT * FROM accounts;

DO $$
DECLARE
    user_input_name TEXT := 'John Doe';
    user_input_password TEXT := 'myPass';
    result INT;
BEGIN
    -- Secure query using parameters
    SELECT COUNT(*) INTO result
    FROM users
    WHERE name = user_input_name
      AND password = user_input_password;

    IF result > 0 THEN
        RAISE NOTICE 'Authentication successful!';
    ELSE
        RAISE NOTICE 'Authentication failed!';
    END IF;
END;
$$;



