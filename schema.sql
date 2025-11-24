CREATE DATABASE IF NOT EXISTS cache_demo;

USE cache_demo;

CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);
