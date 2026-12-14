CREATE DATABASE IF NOT EXISTS emergency_db;
USE emergency_db;

CREATE TABLE IF NOT EXISTS emergency_reports (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(50) NOT NULL,
    location TEXT NOT NULL,
    emergency_type VARCHAR(100) NOT NULL,
    description TEXT,
    report_time DATETIME NOT NULL,
    resolved TINYINT(1) NOT NULL DEFAULT 0
);
