# Student Management System

A beginner-friendly staff-only Django web application with PostgreSQL, student CRUD, search, department filters, summary cards, validation, sign-in and Django admin. Uses Django templates and custom responsive CSS (no external UI library).

## Windows / VS Code setup

1. Install Python 3.12, Git, VS Code, PostgreSQL 16 or newer (with pgAdmin).
2. Extract this folder and open it in VS Code. In Terminal > New Terminal, run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

3. In pgAdmin connect to your local PostgreSQL server using your postgres installation password. Open Query Tool on the postgres database. Execute each statement separately:

```sql
CREATE ROLE student_app LOGIN CREATEDB PASSWORD 'your-own-local-password';
CREATE DATABASE student_db OWNER student_app;
```

CREATEDB lets this local learning account create a temporary database for Django tests. Use a non-privileged application account for real deployment.

4. Open the .env file in VS Code. Insert the same database password, and replace the secret key with a generated secret. Generate a key with:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

5. Run:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the superuser. The Django admin is at /admin/. Add only fictional records.

## Manual checks
- Add a student with roll number CSE001 and email demo@example.com.
- Search by name or roll number and filter by department.
- Edit their name, then delete after confirming.
- Try entering a duplicate roll number. It should be rejected.
- Sign out and confirm records require staff authentication.

## Code map
- students/models.py: Student data schema, model fields, uniqueness.
- students/forms.py: ModelForm and input validation.
- students/views.py: staff authorization, CRUD, search and filtering.
- students/urls.py: URL routing.
- students/templates/: HTML presentation.
- students/static/students/style.css: responsive styling.
- config/settings.py: reads PostgreSQL configuration from .env.
- students/migrations/: database schema migration.
- students/tests.py: automated checks.
- .github/workflows/tests.yml: GitHub Actions CI runs tests with PostgreSQL.

## Push to GitHub
Create an empty repository named student-management-system (do not add a README if using this existing one).
From the project folder:
```
git init
git add .
git status
git commit -m "Build Django student management system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/student-management-system.git
git push -u origin main
```
Check git status before committing: .env must not be staged. Check the Actions tab after pushing. The workflow runs checks and tests, not deployment.

This is a local learning project, not production deployment. Real deployment requires HTTPS, appropriate security settings, secrets management, and a restricted database account.
