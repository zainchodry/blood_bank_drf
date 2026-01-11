# Blood Bank Management System - Django REST Framework

A comprehensive Django REST Framework (DRF) application for managing blood bank operations, including blood inventory, donations, and blood requests.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Authentication](#authentication)
- [Database](#database)
- [Project Apps](#project-apps)
- [Development](#development)
- [Testing](#testing)
- [Contributing](#contributing)

## Features

- **User Management**: Account registration, authentication, and role-based permissions
- **Blood Inventory Management**: Track blood types and availability
- **Donation Management**: Record and manage blood donations
- **Blood Requests**: Submit and track blood requests
- **JWT Authentication**: Secure API access using JSON Web Tokens
- **Permission System**: Fine-grained access control for different user roles
- **RESTful API**: Fully RESTful API design

## Project Structure

```
blood_bank_drf/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── db.sqlite3               # SQLite database
├── README.md                # This file
│
├── blood_bank/              # Main project settings
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # URL routing configuration
│   ├── asgi.py              # ASGI configuration
│   └── wsgi.py              # WSGI configuration
│
├── accounts/                # User accounts app
│   ├── models.py            # Account models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views
│   ├── urls.py              # App URL routing
│   ├── permissions.py       # Custom permissions
│   ├── admin.py             # Django admin configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Unit tests
│   └── migrations/          # Database migrations
│
├── blood/                   # Blood inventory app
│   ├── models.py            # Blood inventory models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views
│   ├── urls.py              # App URL routing
│   ├── permissions.py       # Custom permissions
│   ├── admin.py             # Django admin configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Unit tests
│   └── migrations/          # Database migrations
│
├── donations/               # Blood donations app
│   ├── models.py            # Donation models
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API views
│   ├── urls.py              # App URL routing
│   ├── permissions.py       # Custom permissions
│   ├── admin.py             # Django admin configuration
│   ├── apps.py              # App configuration
│   ├── tests.py             # Unit tests
│   └── migrations/          # Database migrations
│
└── requests/                # Blood requests app
    ├── models.py            # Request models
    ├── serializers.py       # DRF serializers
    ├── views.py             # API views
    ├── urls.py              # App URL routing
    ├── permissions.py       # Custom permissions
    ├── admin.py             # Django admin configuration
    ├── apps.py              # App configuration
    ├── tests.py             # Unit tests
    └── migrations/          # Database migrations
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## Installation

1. **Clone the repository**

   ```bash
   git clone blood_bank_drf.git
   cd blood_bank_drf
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   On Linux/macOS:

   ```bash
   source venv/bin/activate
   ```

   On Windows:

   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Django Settings

The main Django settings are located in [blood_bank/settings.py](blood_bank/settings.py). Key configurations include:

- **DEBUG**: Set to `False` in production
- **ALLOWED_HOSTS**: Configure for your deployment domain
- **SECRET_KEY**: Change this in production
- **INSTALLED_APPS**: Includes accounts, blood, donations, and requests apps

### Environment Variables (Recommended for Production)

Create a `.env` file in the project root:

```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=your-database-url
```

## Running the Application

1. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

2. **Create a superuser (admin)**

   ```bash
   python manage.py createsuperuser
   ```

3. **Start the development server**

   ```bash
   python manage.py runserver
   ```

   The application will be available at `http://127.0.0.1:8000/`

4. **Access the Django Admin**

   Navigate to `http://127.0.0.1:8000/admin/` and log in with your superuser credentials

## API Endpoints

### Base URL

```
http://localhost:8000/api/
```

### Accounts

- `POST /api/accounts/register/` - User registration
- `POST /api/accounts/login/` - User login
- `POST /api/accounts/token/refresh/` - Refresh JWT token
- `GET /api/accounts/profile/` - Get user profile
- `PUT /api/accounts/profile/` - Update user profile

### Blood Inventory

- `GET /api/blood/` - List all blood types
- `POST /api/blood/` - Create new blood type (admin)
- `GET /api/blood/{id}/` - Retrieve blood type details
- `PUT /api/blood/{id}/` - Update blood type
- `DELETE /api/blood/{id}/` - Delete blood type

### Donations

- `GET /api/donations/` - List all donations
- `POST /api/donations/` - Record new donation
- `GET /api/donations/{id}/` - Retrieve donation details
- `PUT /api/donations/{id}/` - Update donation record
- `DELETE /api/donations/{id}/` - Delete donation record

### Requests

- `GET /api/requests/` - List all blood requests
- `POST /api/requests/` - Create new blood request
- `GET /api/requests/{id}/` - Retrieve request details
- `PUT /api/requests/{id}/` - Update blood request
- `DELETE /api/requests/{id}/` - Delete blood request

## Authentication

This project uses JWT (JSON Web Token) authentication with `djangorestframework_simplejwt`.

### Obtaining a Token

1. **Register/Login** to get access token:

   ```bash
   POST /api/accounts/login/
   {
       "username": "your_username",
       "password": "your_password"
   }
   ```

2. **Use the token** in API requests:
   ```bash
   Authorization: Bearer <your_access_token>
   ```

### Token Refresh

Access tokens expire after a set time. Refresh tokens to get new access tokens:

```bash
POST /api/accounts/token/refresh/
{
    "refresh": "<your_refresh_token>"
}
```

## Database

The project uses SQLite by default (`db.sqlite3`). To switch to PostgreSQL or MySQL:

1. Install the appropriate database adapter:

   ```bash
   pip install psycopg2-binary  # for PostgreSQL
   # or
   pip install mysqlclient      # for MySQL
   ```

2. Update the `DATABASES` setting in [blood_bank/settings.py](blood_bank/settings.py)

## Project Apps

### Accounts App

Manages user authentication, registration, and profile management.

**Key Models:**

- User (Django built-in)
- User Profile (if extended)

### Blood App

Manages blood types and inventory tracking.

**Key Models:**

- Blood Type
- Blood Inventory
- Stock History

### Donations App

Manages blood donation records.

**Key Models:**

- Donation
- Donor Information
- Donation History

### Requests App

Manages blood requests from hospitals/patients.

**Key Models:**

- Blood Request
- Request Status
- Request History

## Development

### Creating a New Migration

After modifying models:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Running Tests

```bash
python manage.py test
```

Run tests for a specific app:

```bash
python manage.py test accounts
python manage.py test blood
python manage.py test donations
python manage.py test requests
```

### Code Style

Follow PEP 8 guidelines. Use `flake8` for linting:

```bash
pip install flake8
flake8 .
```

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Write or update tests
4. Submit a pull request

## License

[Add your license information here]

## Support

For issues or questions, please contact the development team or create an issue in the repository.

---

**Last Updated**: January 11, 2026
**Django Version**: 5.2.10
**Python Version**: 3.8+
