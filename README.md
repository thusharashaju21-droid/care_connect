# Care Connect – Doctor Appointment Booking API

## Project Overview

Care Connect is a Django REST Framework-based Doctor Appointment Booking API designed to manage doctor information and patient appointments.

The application allows users to view and manage doctor details, register accounts, and book appointments with automatic token number and appointment time allocation.

## Features

### Doctor Management
- Create and list doctor details.
- Retrieve individual doctor information.
- Update and delete doctor records.
- Manage doctor specialization, qualification, consultation fee and email.

### Appointment Management
- Book appointments with available doctors.
- View appointment details.
- Update and delete appointments.
- Validate appointment dates to prevent booking for past dates.
- Generate automatic token numbers for appointments.
- Assign appointment times at 15-minute intervals.
- Limit appointments to 25 slots per doctor per day in the V2 booking flow.

### User Authentication
- User registration.
- Basic Authentication for protected appointment endpoints.
- Authenticated appointment management.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Basic Authentication
- REST APIs

## Project Structure

```text
care_connect/
│
├── bookings/
│   ├── models.py
│   ├── serializers.py
│   └── views.py
│
├── bookings_v2/
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── staff/
│   ├── models.py
│   └── views.py
│
├── staff_v2/
│   ├── serializers.py
│   └── views.py
│
├── care_connect/
│   ├── settings.py
│   └── urls.py
│
├── APIDOC.http
├── manage.py
└── db.sqlite3
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/thusharashaju21-droid/care_connect.git
```

2. Navigate to the project directory:

```bash
cd care_connect
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install django djangorestframework
```

6. Apply migrations:

```bash
python manage.py migrate
```

7. Run the development server:

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/doctors/` | List doctors |
| POST | `/doctors/` | Create doctor |
| GET | `/doctors/<id>/` | Retrieve doctor |
| PUT | `/doctors/<id>/` | Update doctor |
| DELETE | `/doctors/<id>/` | Delete doctor |
| GET | `/v2/doctors/` | List doctors (V2) |
| POST | `/v2/doctors/` | Create doctor (V2) |
| POST | `/v2/admin-register/` | Register admin |
| POST | `/appoinment/` | Create appointment |
| GET | `/appoinment/` | List appointments |
| POST | `/v2/bookings/signup/` | Register user |
| GET/POST | `/v2/bookings/appointment/` | List or create appointments |
| GET/PUT/DELETE | `/v2/bookings/appointment/<id>/` | Retrieve, update or delete appointment |

## API Testing

API endpoints can be tested using:

- Postman
- VS Code REST Client

The `APIDOC.http` file contains sample API requests.

## Developer

**Thushara V S**

Junior Python Developer

GitHub: https://github.com/thusharashaju21-droid
