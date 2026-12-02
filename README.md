# Event Registration System

A Django-based backend project developed as part of the CodeAlpha Backend Development Internship.

## Project Description

The Event Registration System allows users to view available events, register for events, view their registrations, and cancel registrations through API endpoints.

## Technologies Used

- Python
- Django
- SQLite
- Django REST-style JSON APIs
- Git and GitHub

## Features

1. View all available events.
2. View details of a single event.
3. Register for an event using name and email.
4. View registrations using an email address.
5. Cancel an existing registration.
6. Manage events and registrations through Django Admin Panel.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/events/` | View all events |
| GET | `/events/1/` | View event details |
| POST | `/register/` | Register for an event |
| GET | `/registrations/?email=test@example.com` | View registrations |
| DELETE | `/cancel-registration/1/` | Cancel registration |

## Installation and Setup

1. Clone the repository:

   `git clone https://github.com/jitsaran0786-coder/CodeAlpha_Event_Registration.git`

2. Open the project folder:

   `cd CodeAlpha_Event_Registration`

3. Create and activate a virtual environment.

4. Install Django:

   `pip install django`

5. Apply migrations:

   `python manage.py migrate`

6. Create an admin account:

   `python manage.py createsuperuser`

7. Start the development server:

   `python manage.py runserver`

## Admin Panel

Open the following URL after starting the server:

`http://127.0.0.1:8000/admin/`

Log in using your superuser credentials.

## Project Status

Core backend APIs and Django Admin Panel have been implemented and tested.

## Note

This is an internship learning project. The registration and cancellation APIs are demonstration endpoints and require additional authentication and authorization before production use.