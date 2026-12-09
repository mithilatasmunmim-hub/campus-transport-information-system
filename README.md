
# Campus Transport Information System

## Project Overview

Campus Transport Information System is a web-based application developed using Django. It helps university students access campus bus routes, view bus schedules, request seats, and check transport announcements.

The system also provides an Admin Panel to manage routes, buses, schedules, bookings, and announcements.

## Features

### Student Features
- Student Registration
- Student Login and Logout
- View Available Bus Routes
- View Route Details and Bus Stops
- View Bus Schedules
- Request Bus Seats
- View Personal Booking History
- Update Pending Bookings
- Delete Pending Bookings
- View Transport Announcements

### Admin Features
- Manage Student Profiles
- Manage Bus Routes and Stops
- Manage Buses and Bus Schedules
- View Student Booking Requests
- Approve or Reject Bookings
- Manage Transport Announcements
- Validate Bus Seat Capacity

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite Database
- PyCharm IDE

## Project Structure

campus_transport/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── transport/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   │   └── transport/
│   │       └── style.css
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── db.sqlite3

## Installation and Setup

### 1. Clone or Download the Project

Download the project source code to your computer.

### 2. Create a Virtual Environment

python -m venv .venv

### 3. Activate Virtual Environment (Windows)

.venv\Scripts\activate

### 4. Install Required Packages

python -m pip install django pillow

### 5. Apply Database Migrations

python manage.py migrate

### 6. Create Admin Account

python manage.py createsuperuser

### 7. Run the Development Server

python manage.py runserver

### 8. Open the Application

Home Page:
http://127.0.0.1:8000/

Admin Panel:
http://127.0.0.1:8000/admin/

## Automated Testing

Run the following command to execute all automated tests:

python manage.py test

## Database

The project uses SQLite as its database.

## Conclusion

The Campus Transport Information System provides a simple platform for managing university transportation services. It helps students access transport information and request bus seats while allowing administrators to manage bookings and transport-related information.
