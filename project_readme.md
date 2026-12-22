# Project 14: Protecting a Medical Database Against Unauthorized Access

## Short Project Description
A Python and SQLite mini-project demonstrating Role-Based Access Control (RBAC), parameterized queries to prevent SQL injection, field-level data masking for receptionists, rejection of unauthorized read/insert/update operations, and persistent audit logging of both allowed and denied actions.

## User Profiles & Privileges
- **admin**: Full read, insert, and update access to patient records; can view audit logs.
- **doctor**: Can read and insert patient records; cannot update existing records.
- **receptionist**: Can read and insert basic patient records (clinical fields masked/pending); cannot update records.
- **auditor**: Read-only access to the `audit_log` table; cannot read, insert, or update `patients`.
- **guest**: No access to patient records or audit logs (all operations denied and logged).

## SQL Injection Prevention
This program uses **parameterized queries** (`?` placeholders in `sqlite3`) for all SQL operations involving user input. Parameterized queries separate the SQL code structure from the user-supplied data. Even if a malicious user enters something like `' OR '1'='1` or `'; DROP TABLE patients; --`, SQLite treats it strictly as a literal text value rather than executable SQL code.

## Programming Language Used
Python 3 (using the built-in `sqlite3` module).

## Required Libraries or Dependencies
No external third-party packages are required. Only the Python 3 Standard Library is used:
- `sqlite3`
- `datetime`
- `typing`

## How to Run the Program
```bash
python3 medical_db.py
```