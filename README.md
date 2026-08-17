<<<<<<< HEAD
# Robotics Project

A Django web application for creating, managing, and exporting robotics-related student reports.

## Overview

This project allows users to:

- create a report with student details and robotics topic
- view a list of all saved reports
- open a detailed report page
- generate a PDF version of a report
- store report data in SQLite during development

The application is organized as a small Django project with a single `reports` app.

## Features

- Report form with fields for:
  - student name
  - roll number
  - report title
  - topic selection
  - report content
  - references
- Auto-generated word count for each report
- Report listing and detail views
- PDF export for each report
- Clean Django template-based interface

## Tech Stack

- Python
- Django
- SQLite
- HTML/CSS

## Project Structure

```text
robotics_project/
├── manage.py
├── db.sqlite3
├── reports/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── pdf_generator.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── robotics_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── README.md
```

## Installation

1. Clone the project:

```bash
git clone <repository-url>
cd robotics_project
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

3. Install Django:

```bash
pip install django
```

4. Run database migrations:

```bash
python manage.py migrate
```

## Running the App

Start the development server:

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/reports/
```

## Application Routes

- `/reports/` - home/list page
- `/reports/create/` - create a new report
- `/reports/<report_id>/` - report details
- `/reports/<report_id>/pdf/` - download PDF

## Notes

- This project is configured for local development and uses SQLite by default.
- The secret key and debug settings are currently set for development use and should be adjusted before deployment.

## License

This project is for educational and personal use.
=======
# codealpha_task1
Robotics Project
>>>>>>> feabf7920cf1ab4bf7943a11b9d2c702f33951ca
