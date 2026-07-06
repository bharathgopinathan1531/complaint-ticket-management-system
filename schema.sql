CREATE TABLE users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT NOT NULL,
email TEXT UNIQUE NOT NULL,
password TEXT NOT NULL,
role TEXT NOT NULL
);

CREATE TABLE customers(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
email TEXT UNIQUE NOT NULL,
phone TEXT NOT NULL,
address TEXT NOT NULL
);

CREATE TABLE tickets(
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_id INTEGER,
assigned_agent_id INTEGER,
title TEXT NOT NULL,
description TEXT,
priority TEXT,
category TEXT,
status TEXT,
FOREIGN KEY(customer_id) REFERENCES customers(id),
FOREIGN KEY(assigned_agent_id) REFERENCES users(id)
);