-- Part 1: Creating tables university, scientists, and joining them
--Drop tables in case they already exist in the database
DROP TABLE IF EXISTS scientist, university;

--Create tables
CREATE TABLE university (uni_id INT PRIMARY KEY, 
uniname varchar (30));

CREATE TABLE scientist (sci_id INT PRIMARY KEY, 
                        firstname VARCHAR(100), 
                        lastname VARCHAR(100), 
                        uni_id INT REFERENCES university (uni_id));

-- Populate tables
INSERT INTO university (uni_id, uniname) VALUES
    (124, 'Trinity College Dublin'),
    (125, 'University College Dublin'),
    (126, 'Dublin City University'),
    (127, 'University College Cork'),
    (128, 'National University of Ireland');

INSERT INTO scientist VALUES
    (4, 'Niels', 'Bohr', 124),
    (5, 'Richard', 'Feynman', NULL),
    (6, 'Stephen', 'Hawking', 126),
    (7, 'Alan', 'Turing', 127),
    (8, 'Barbara', 'McClintock', 128),
    (9, 'Erwin', 'Schrodinger', NULL),
    (10, 'Marie', 'Curie', 125),
    (11, 'Max', 'Planck', 126),
    (12, 'Ada', 'Lovelace', 127),
    (13, 'Carl', 'Sagan', 128);


--Select data from both tables
SELECT university.uni_id, uniname, sci_id, firstname,lastname FROM scientist 
JOIN university ON university.uni_id = scientist.uni_id;



--Part 2: adding table research and joining three tables
--Drop table
DROP TABLE IF EXISTS research;

--Create table research
CREATE TABLE research (
    research_id INT PRIMARY KEY,
    title VARCHAR(255),
    sci_id INT REFERENCES scientist(sci_id)
);

-- Populate the research table
INSERT INTO research (research_id, title, sci_id) VALUES
    (104, 'Copenhagen Interpretation', NULL),
    (105, 'Quantum Electrodynamics', 5),
    (106, 'Black Hole Information Paradox', 6),
    (107, 'Turing Machine', 7),
    (108, 'Jumping Genes', NULL),
    (109, 'Schrödinger Equation', 9),
    (110, 'Radioactive Elements Discovery', 10);

--Join the three tables
-- Query to join the tables
SELECT
    scientist.firstname,
    scientist.lastname,
    university.uniname,
    research.title
FROM
    scientist
JOIN
    university ON scientist.uni_id = university.uni_id
JOIN
    research ON scientist.sci_id = research.sci_id;

--Part 3: Presenting data in ascending or descending order

-- University name in ascending order
SELECT university.uni_id, uniname, sci_id, firstname,lastname FROM scientist JOIN university USING (uni_id) ORDER BY uniname ASC;

-- University ID in descending order
SELECT university.uni_id, uniname, sci_id, firstname,lastname FROM scientist JOIN university USING (uni_id) ORDER BY uni_id DESC;

-- Select universities that start with U
SELECT university.uni_id, uniname, sci_id, firstname,lastname FROM scientist JOIN university USING (uni_id) WHERE uniname LIKE 'U%';


-- Select universities that start with U and order the data in descending order of firstname
SELECT university.uni_id, uniname, sci_id, firstname,lastname FROM scientist JOIN university USING (uni_id) WHERE uniname LIKE 'U%' ORDER BY firstname DESC;

-- Non-equi join
SELECT s.firstname, s.lastname, r.title
FROM scientist s
INNER JOIN research r
ON s.sci_id < r.research_id;


-- Cross join: Combine every scientist with every university
SELECT
    scientist.firstname,
    scientist.lastname,
    university.uniname
FROM
    scientist
CROSS JOIN
    university;

--Left JOIN: Find all scientists and their associated universities (including those without a university)
SELECT
    scientist.firstname,
    scientist.lastname,
    university.uniname
FROM
    scientist
LEFT JOIN
    university
ON
    scientist.uni_id = university.uni_id;

-- RIGHT JOIN: Find all research projects and their associated scientists (including research projects without associated scientists)
SELECT
    scientist.firstname,
    scientist.lastname,
    research.title
FROM
    scientist
RIGHT JOIN
    research
ON
    scientist.sci_id = research.sci_id;

-- Full JOIN
SELECT
    scientist.firstname,
    scientist.lastname,
    university.uniname
FROM
    scientist
FULL JOIN
    university ON scientist.uni_id = university.uni_id;





