--Drop table "users"
DROP TABLE IF EXISTS users;

-- Create table "users"
CREATE TABLE users (
    user_id serial PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    age INT NOT NULL
);

-- Add a constraint to ensure email addresses end with "@gmail.com"
ALTER TABLE users
	ADD CONSTRAINT check_email
	CHECK (email LIKE '%@gmail.com');

ALTER TABLE users
	ADD COLUMN country varchar (50) 
	CHECK (country IN ('Brazil', 'South Africa'));

-- Add a constraint to enforce an age range between 18 and 65
ALTER TABLE users
	ADD CONSTRAINT check_age_range
	CHECK (age BETWEEN 18 AND 65);

-- Insert some sample data
INSERT INTO users (username, email, age, country)
	VALUES
    	('user1', 'user1@gmail.com', 25, 'Brazil'),
    	('user2', 'user2@yahoo.com', 30, 'South Africa'), -- This should violate the email constraint
    	('user3', 'user3@gmail.com', 16, 'Brazil'), -- This should violate the age constraint
    	('user4', 'user4@gmail.com', 45, 'France'); -- This should violate the age coinstraint

-- Attempt to insert data that violates constraints
-- This will result in errors
INSERT INTO users (username, email, age)
VALUES
    ('user5', 'user5@gmail.com', 70), -- Age constraint violation
    ('user6', 'user6@hotmail.com', 28); -- Email constraint violation

-- Query the table
SELECT * FROM users;