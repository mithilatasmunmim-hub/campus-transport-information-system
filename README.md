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

```text
campus_transport/
│
├── accounts/
├── transport/
├── config/
├── templates/
├── static/
├── manage.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mithilatasmunmim-hub/campus-transport-information-system.git
```

### 2. Navigate to the Project Folder

```bash
cd campus-transport-information-system
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install Required Packages

```bash
python -m pip install -r requirements.txt
```

### 6. Create the Environment File

Create a file named `.env` in the project root directory.

Add the following line:

```text
DJANGO_SECRET_KEY=your-secret-key
```

Replace `your-secret-key` with a Django secret key.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

### 10. Open the Application

Home Page: http://127.0.0.1:8000/

Admin Panel: http://127.0.0.1:8000/admin/

## Database

The project uses SQLite as its database. The database file is created locally when migrations are applied.

## Conclusion

The Campus Transport Information System provides a simple platform for managing university transportation services. It helps students access transport information and request bus seats while allowing administrators to manage bookings and transport-related information.
## Team Members

| Name | Student ID | GitHub Username |
|---|---|---|
| Mithila Tasmun Mim | 24101207 | mithilatasmunmim-hub |
| Sabrin Akter | 24101199 | sak2004-S |