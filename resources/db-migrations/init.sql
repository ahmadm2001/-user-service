-- יצירת טבלת משתמשים
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    age INT,
    address TEXT,
    joining_date DATE NOT NULL,
    is_registered BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- הכנסת נתונים לדוגמה
INSERT INTO users (first_name, last_name, email, age, address, joining_date, is_registered) 
VALUES 
    ('John', 'Doe', 'john.doe@example.com', 30, '123 Main St, Tel Aviv', '2024-01-15', TRUE),
    ('Jane', 'Smith', 'jane.smith@example.com', 25, '456 Elm St, Jerusalem', '2024-02-20', TRUE),
    ('Bob', 'Johnson', 'bob.johnson@example.com', 35, '789 Oak St, Haifa', '2024-03-10', FALSE),
    ('Alice', 'Williams', 'alice.williams@example.com', 28, '321 Pine St, Beer Sheva', '2024-04-05', TRUE),
    ('Charlie', 'Brown', 'charlie.brown@example.com', 32, '654 Maple St, Eilat', '2024-05-12', TRUE);
