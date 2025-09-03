# Django Function Testing Project

This project demonstrates how to test functions and views in Django, following the examples provided.

## Project Structure

```
functions_testing/
├── manage.py
├── requirements.txt
├── functions_testing/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── testapp/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Setup Instructions

1. **Install Django** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations** (optional for this simple example):
   ```bash
   python manage.py migrate
   ```

## Running Tests

To run all tests:
```bash
python manage.py test
```

To run specific test classes:
```bash
python manage.py test testapp.tests.FunctionTests
python manage.py test testapp.tests.ViewTests
```

## What's Being Tested

### Function Tests (`FunctionTests`)
- Tests the `add_numbers(a, b)` function with various inputs
- Includes positive numbers, negative numbers, and zero
- Uses `assertEqual` and `assertNotEqual` assertions

### View Tests (`ViewTests`)
- Tests the `hello` view that returns "Hello, Django!"
- Checks HTTP status code (200)
- Verifies response content contains expected text
- Uses Django's test client to simulate HTTP requests

## Test Examples Included

1. **Simple Function Testing**: Testing a basic `add_numbers` function
2. **Django View Testing**: Testing an HTTP view that returns a response

Both examples follow Django's testing best practices using `TestCase` class.