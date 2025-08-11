# Task Manager API (Django 5 + DRF)

A RESTful API for managing tasks with authentication, built using Django 5 and Django REST Framework.

## Features
- CRUD operations for tasks
- JWT authentication
- Filtering and pagination
- Role-based permissions
- OpenAPI/Swagger documentation

## Setup
```bash
git clone <repo_url>
cd task_manager_api
pip install virtualenv
virtualenv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## To run tests
```bash
python manage.py test tasks.tests
```

## File structure
```bash
task_manager/
├─ taskmanager/              # Django project
│  ├─ settings.py
│  ├─ urls.py
│  └─ wsgi.py / asgi.py
├─ tasks/                    # app
│  ├─ migrations/
│  ├─ models.py
│  ├─ serializers.py
│  ├─ views.py
│  ├─ permissions.py
│  ├─ filters.py
│  ├─ tests.py
│  └─ urls.py
├─ users/                     # app
│  ├─ views.py
│  └─ serializers.py
├─ requirements.txt
├─ manage.py
└─ README.md
```