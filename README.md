# Kanmind Backend

REST API for Kanmind, a Kanban-style project management tool. Users register, create boards, invite members and manage tasks and comments on those boards. Built with Django and Django REST Framework, it is meant to be consumed by a separate frontend: https://github.com/Developer-Akademie-Backendkurs/project.KanMind.

## Quickstart

**Prerequisites:** Python 3.12+, Git. Stack: Django 6.1, Django REST Framework 3.18, SQLite.

**Linux / macOS**
```bash
git clone https://github.com/alinedobo/da-be-kanmind-v2.git
cd da-be-kanmind-v2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.template .env
python3 manage.py migrate
python3 manage.py runserver
```

**Windows (PowerShell)**
```powershell
git clone https://github.com/alinedobo/da-be-kanmind-v2.git
cd da-be-kanmind-v2
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.template .env
python manage.py migrate
python manage.py runserver
```

Before `migrate`, open `.env` and set your own `SECRET_KEY` (see [Configuration](#configuration)).
The API is then available at `http://127.0.0.1:8000/api/`.

## Usage

### Configuration

| Setting | Where | Purpose |
| --- | --- | --- |
| `SECRET_KEY` | `.env` | Required. The server will not start without it. |
| `CORS_ALLOWED_ORIGINS` | `core/settings.py` | Frontend origins that may call the API (ports 4200 and 5500 are preset). |
| `ALLOWED_HOSTS` | `core/settings.py` | Hosts the API answers to (`127.0.0.1` by default). |

Generate a new secret key (Linux/macOS use `python3`, Windows uses `python`):
```bash
python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Admin Superuser

Create an admin account to use the Django admin site at `http://127.0.0.1:8000/admin/`.

**Linux / macOS**
```bash
python3 manage.py createsuperuser
```

**Windows (PowerShell)**
```powershell
python manage.py createsuperuser
```

Enter a username, an email and a password when prompted.

### Authentication

Register or log in to receive a token, then send it with every other request:
```
Authorization: Token <your-token>
```

### Endpoints

| Method | Path | Access |
| --- | --- | --- |
| POST | `/api/registration/` | Public |
| POST | `/api/login/` | Public |
| GET, POST | `/api/boards/` | Logged in |
| GET, PATCH | `/api/boards/{board_id}/` | Board owner or member |
| DELETE | `/api/boards/{board_id}/` | Board owner |
| GET | `/api/email-check/?email=` | Logged in |
| GET | `/api/tasks/assigned-to-me/` | Logged in |
| GET | `/api/tasks/reviewing/` | Logged in |
| POST | `/api/tasks/` | Board owner or member |
| PATCH | `/api/tasks/{task_id}/` | Board member |
| DELETE | `/api/tasks/{task_id}/` | Task creator or board owner |
| GET, POST | `/api/tasks/{task_id}/comments/` | Board owner or member |
| DELETE | `/api/tasks/{task_id}/comments/{comment_id}/` | Comment author |

## Project Structure

```
core/             project settings and root URL configuration
user_auth_app/    registration, login, email check
boards_app/       boards and board members
task_app/         tasks and comments
```
Each app keeps its serializers, views, URLs and permissions in an `api/` folder.

## Notes

- The board of an existing task cannot be changed (PATCH with `board` returns 400).
- Assignee and reviewer of a task must be members of its board.
- Deleting a board also deletes its tasks and comments.
- `DEBUG = True` and SQLite are meant for development only.
