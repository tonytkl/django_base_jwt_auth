# Django Base JWT Auth

A minimal Django project providing base authentication using JWT (JSON Web Tokens). Designed to be extended by other projects requiring secure authentication. No additional functionality beyond authentication is included.

## Features

- JWT-based authentication endpoints
- Easily extensible for custom user models and permissions
- Clean, minimal codebase for rapid integration

## Requirements

- Python 3.8+
- [Pipenv](https://pipenv.pypa.io/en/latest/)
- Django
- djangorestframework
- djangorestframework-simplejwt

## Installation

```bash
git clone https://github.com/yourusername/django_base_jwt_auth.git
cd django_base_jwt_auth
pipenv install
```

## Usage

1. Set database URL in `.env` file:
    ```
    DATABASE_URL=sqlite:///db.sqlite3
    ```
   Adjust the database URL as needed for your environment.

2. Activate the virtual environment:
    ```bash
    pipenv shell
    ```
3. Run migrations:
    ```bash
    python manage.py migrate
    ```
4. Start the development server:
    ```bash
    python manage.py runserver
    ```

## Authentication Endpoints

- `/api/token/` - Obtain JWT token pair (access & refresh)
- `/api/token/refresh/` - Refresh access token

## Extending

To add more functionality, fork or clone this repository and build your Django apps on top of the base authentication.

## License

MIT
