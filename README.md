# 📚 Database Projects

This repository contains two Python-based database projects demonstrating the use of **SQL (PostgreSQL)** and **NoSQL (MongoDB)** concepts.  
Each project focuses on connecting to the database, performing CRUD operations, and managing data efficiently using Python and environment variables.

---

## 🗂 Project Structure
Database-Projects/
│
├── SQL_Python/
│ └── main.py
│
├── NoSQL_Python/
│ ├── helper.py
│ └── main.py
│
├── .gitignore
└── README.md


---

## ⚙️ Projects Overview

### 🧩 SQL_Python
- Connects to a **PostgreSQL** database using `psycopg2`.
- Demonstrates table creation, foreign key relationships, and data querying.
- Uses `.env` for secure credential management.

### 🪣 NoSQL_Python
- Connects to a **MongoDB** database using `pymongo`.
- Covers CRUD operations and basic data handling.
- Implements environment variables for connection security.

---

## 🔑 Environment Variables

Each project has a `.env` file (not uploaded for security).  
Example format:
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432


---

## 🧠 Learning Objectives

- Practice integrating Python with both SQL and NoSQL databases.
- Understand CRUD operations in both environments.
- Apply environment variables for secure database handling.

---

## 🪴 Branching Strategy

| Branch | Description |
|--------|--------------|
| `main` | Base branch (contains documentation) |
| `feature/sql` | SQL project files |
| `feature/nosql` | NoSQL project files |

---

## 💻 Requirements

Install dependencies:
```bash
pip install -r requirements.txt

---

Shahd alharbi
