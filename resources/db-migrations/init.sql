DROP TABLE IF EXISTS user;

CREATE TABLE user (
    id INT(11) NOT NULL AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(300) NOT NULL DEFAULT '',
    last_name VARCHAR(300) NOT NULL DEFAULT '',
    email VARCHAR(300) NOT NULL DEFAULT '',
    age INT NULL,
    address VARCHAR(300) NULL,
    joining_date DATE NOT NULL DEFAULT (CURRENT_DATE),
    is_registered BOOLEAN NOT NULL DEFAULT FALSE,
    CONSTRAINT uq_users_email UNIQUE (email),
    CONSTRAINT chk_users_age CHECK (age IS NULL OR age >= 0)
);
