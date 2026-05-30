# Quotes Web Application

## Description

This project is a Django web application for managing and displaying quotes.

The application allows users to:

* View quotes and authors
* View detailed author information
* Filter quotes by tags
* Register and authenticate users
* Add new authors
* Add new quotes
* Browse quotes with pagination
* View the top 10 most popular tags

The project uses Django authentication and a PostgreSQL/SQLite database for storing authors, quotes, tags, and user information.

---

## Technologies Used

* Python 3
* Django
* SQLite3
* HTML
* CSS

---

## Features

### Public Features

* View all quotes
* View author details
* Filter quotes by tag
* Pagination of quote lists
* Top 10 tags section

### Authorized User Features

* User registration
* User login/logout
* Add author
* Add quote

---

## Project Structure

```text
quotes/
├── models.py
├── views.py
├── forms.py
├── urls.py
└── templates/

users/
├── views.py
├── forms.py
├── urls.py
└── templates/

config/
├── settings.py
├── urls.py
└── wsgi.py
```

---

## Installation

Clone the repository:

```bash
git clone <repository_url>
```

Navigate to the project folder:

```bash
cd goit-pyweb-hw-10
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

Run the server:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000
```

---

## Author

Lesya Sakhnovska

GoIT Python Web Development Course – Homework 10
