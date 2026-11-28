# Student Attendance Management System

A Smart Web-Based Student Attendance Management System built using HTML, CSS, JavaScript, Python Flask, and MySQL.

## Features
- Role-based login for Admin, Faculty, and Students
- Student check-in and check-out
- Faculty attendance management
- Leave requests and approval workflows
- Attendance history and reports

## Technologies Used
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: MySQL

## Backend Setup

1. Create a Python virtual environment:
   python -m venv venv

2. Activate the virtual environment.

3. Install dependencies:
   pip install -r requirements.txt

4. Create the MySQL database student_attendance_db and import database/schema.sql.

5. Copy .env.example to .env and configure your database credentials.

6. Navigate to backend:
   cd backend

7. Create the first admin:
   python create_admin.py

8. Start the Flask server:
   python app.py

Backend runs at http://127.0.0.1:5000

Frontend should run at http://127.0.0.1:5500.
