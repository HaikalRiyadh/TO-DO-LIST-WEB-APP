
# Django Todo List (simple)

A minimal Django project with one app `todos` implementing a Todo/Project list.
Features:
- Add project
- Edit project
- Delete project
- Toggle complete / incomplete
- Basic Bootstrap-based templates

## Run locally (Linux / macOS / WSL / Windows with Python)
1. Create virtualenv and activate it:
   ```bash
   python -m venv env
   source env/bin/activate   # on Windows: env\Scripts\activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Apply migrations and run server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
4. Open http://127.0.0.1:8000/

