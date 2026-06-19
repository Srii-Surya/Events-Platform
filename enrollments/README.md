# Events Platform Backend

Backend API built using Django REST Framework.

## Features

* User Signup
* Email OTP Verification
* JWT Authentication
* Role Based Access Control

  * Seeker
  * Facilitator
* Event Creation
* Event Listing
* Event Search
* Event Enrollment
* Capacity Validation
* Duplicate Enrollment Prevention
* My Events API
* My Enrollments API

## Tech Stack

* Python
* Django
* Django REST Framework
* MySQL
* JWT Authentication

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd events-platform
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Start Server

```bash
python manage.py runserver
```

Server URL:

```text
http://127.0.0.1:8000/
```

## Authentication APIs

### Signup

POST

```text
/auth/signup/
```

### Verify Email

POST

```text
/auth/verify-email/
```

### Login

POST

```text
/api/token/
```

### Refresh Token

POST

```text
/api/token/refresh/
```

## Event APIs

### List Events

GET

```text
/events/
```

### Search Events

GET

```text
/events/?search=python
```

### Create Event

POST

```text
/events/
```

## Enrollment APIs

### Enroll in Event

POST

```text
/enrollments/<event_id>/
```

### My Enrollments

GET

```text
/enrollments/my-enrollments/
```

### My Events

GET

```text
/enrollments/my-events/
```

## Roles

### Seeker

* View events
* Enroll in events

### Facilitator

* Create events
* Manage own events

