# Complaint & Ticket Management System

## Overview

A FastAPI-based Complaint & Ticket Management System that allows customers to create complaints, support agents to manage assigned tickets, and administrators to manage the entire system.

---

## Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- JWT Authentication
- Uvicorn

---

## Features

### Authentication
- User Registration
- User Login
- JWT Authentication
- Roles:
  - Admin
  - SupportAgent
  - Customer

### Customer Management
- Create Customer
- View Customers
- Update Customer
- Delete Customer

### Ticket Management
- Create Ticket
- View Tickets
- Update Ticket
- Delete Ticket

### Ticket Assignment
- Assign Ticket to Support Agent
- View Agent Tickets

### Search & Reports
- Search Tickets by Title
- Filter by Priority
- Filter by Status
- Customer Ticket History
- Pagination

### Validation & Security
- Unique Email
- Phone Validation
- JWT Authentication
- Business Rules

---

## Project Structure

```
app/
│
├── auth/
├── models/
├── routes/
├── schemas/
├── services/
├── database.py
├── dependencies.py
└── main.py
```

---

## Installation

```bash
git clone <repository-url>

cd complaint_ticket_management

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

---

## Run Project

```bash
uvicorn app.main:app --reload
```

---

## Swagger

```
http://127.0.0.1:8000/docs
```

---

## Database

SQLite

```
complaint.db
```

---

## Author

**Bharath G**