# Kanmind: Progress Report and Remaining Tasks

Status as of 3 December 2026, based on reading the zipped code, the API documentation and the Definition of Done checklist. The code could not be run, so behaviour described as "expected" is untested.

## 1) Progress report

**Overall: about 45%** (up from about 35%). Endpoints are about 60% done. The Definition of Done (tests, README, clean code) is about 25%.

### Endpoints (16 in the documentation)

Working as documented: login, `GET /api/boards/`, `POST /api/boards/`, `GET /api/email-check/`.

| Endpoint | Status | What's off |
| --- | --- | --- |
| `POST /api/registration/` | Almost | The response also contains `username`, which isn't in the documentation. |
| `GET /api/boards/{id}/` | Almost | No `comments_count` in the tasks (postponed). |
| `PATCH /api/boards/{id}/` | Partly | Works, but the response has the wrong shape. It needs `id`, `title`, `owner_data`, `members_data`. Currently `members` are ids, plus `owner_id` and `tasks`. |
| `DELETE /api/boards/{id}/` | Almost | The permission also lets a superuser delete. The documentation says owner only. |
| `GET /api/tasks/assigned-to-me/` and `/reviewing/` | Almost | No `comments_count`. |
| `POST /api/tasks/` | Partly | Only the board owner may create, but the documentation says any member. Assignee and reviewer aren't checked against the board's members. No `comments_count`. |
| `PATCH` and `DELETE /api/tasks/{id}/` | Missing |  |
| Comments: `GET`, `POST`, `DELETE` | Missing | The Comment model doesn't exist yet. |

Not in the documentation:

- `GET /api/tasks/all/` returns every task of every board to any logged-in user. It should go.
- The board detail view also accepts `PUT`.

### Definition of Done

| Item | Status |
| --- | --- |
| Project structure (`core`, `api/` folders, per-app URLs, central routing) | Done |
| `requirements.txt` | Present, looks complete |
| Serializers with explicit fields | Done |
| Test coverage of at least 95% | Not started (all `tests.py` files are empty) |
| English `README.md` | Missing |
| `.gitignore` | Missing (no database file in the zip, which is good) |
| Functions of at most 14 lines | 5 are too long: `UserSerializer.save` (19), `CustomLoginSerializer.validate` (21), `RegistrationView.post` (19), `CustomLoginView.post` (18), `EmailCheckView.get` (26) |
| No commented-out code | Left in `boards_app/api/permissions.py` and `user_auth_app/api/urls.py`. No `print()` anywhere. |
| PEP8 | Lines over 79 characters in 9 files, trailing spaces in 6, no final newline in 11. Several unused imports. |
| Grouped and sorted imports | Not yet |
| Docstrings | None |
| Admin usable | No model is registered |
| `__str__` and `Meta` on models | Missing |

Correction to an earlier statement: a `ModelSerializer` does apply the model's `max_length` to a `TextField` on API input. A test with a 501-character description will confirm it.

## 2) Tasks to finish the project

### 1. Small fixes

- Remove `username` from the registration response.
- Remove the superuser condition from the board DELETE rule.
- Delete the `tasks/all/` view and route.
- Limit the board detail view to GET, PATCH and DELETE. Look up `http_method_names`: [docs](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.http_method_names).

### 2. PATCH board response

- Input and output have different shapes. Members go in as ids and come out as objects under `members_data`, with the owner under `owner_data`.
- Think about which fits: read-only fields with `source`, or overriding `to_representation`.
- Docs: [`source`](https://www.django-rest-framework.org/api-guide/fields/#source), [`to_representation`](https://www.django-rest-framework.org/api-guide/serializers/#to_representationself-instance), [nested relationships](https://www.django-rest-framework.org/api-guide/relations/#nested-relationships).

### 3. Fix `POST /api/tasks/`

- **Permission:** change `CanCreateTask` so owner or member is allowed. The logic already exists in `IsOwnerOrMember`.
- **Missing or non-numeric `board`:** the documentation wants a 400. As written, a 404 is expected for a missing value and possibly a 500 for something like `"abc"`. Test both.
- **Validation:** assignee and reviewer must belong to the board. This belongs in the serializer's `validate()`.
- **Decision:** does the owner count as a board member for assignee and reviewer? The documentation doesn't say. Pick one rule and use it everywhere.
- Docs: [custom permissions](https://www.django-rest-framework.org/api-guide/permissions/#custom-permissions), [object-level validation](https://www.django-rest-framework.org/api-guide/serializers/#object-level-validation), [`get_object_or_404`](https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/#get-object-or-404).

### 4. Comment model and `comments_count`

- **Model:** `task` (with a `related_name`), `author`, `content` and `created_at`, filled in automatically. Order by creation date, oldest first. Then run migrations.
- **`comments_count`:** add it to the task serializers, as for the board counts. The PATCH task response must not include it.
- Docs: [`auto_now_add`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now_add), [Meta `ordering`](https://docs.djangoproject.com/en/6.1/ref/models/options/#ordering), [SerializerMethodField](https://www.django-rest-framework.org/api-guide/fields/#serializermethodfield).

### 5. Comment endpoints

- `GET` and `POST` on `/api/tasks/<task_id>/comments/`, and `DELETE` on `/api/tasks/<task_id>/comments/<comment_id>/`.
- **404:** the task must exist.
- **403:** only board members may read or write.
- **Author:** shown as the full name text, and set on the server when saving.
- **DELETE:** only the comment's author may delete, and the comment must belong to that task, so filter by both ids.
- Docs: [ListCreateAPIView](https://www.django-rest-framework.org/api-guide/generic-views/#listcreateapiview), [URL dispatcher](https://docs.djangoproject.com/en/6.1/topics/http/urls/), [custom permissions](https://www.django-rest-framework.org/api-guide/permissions/#custom-permissions).

### 6. `PATCH` and `DELETE /api/tasks/<task_id>/`

- The documentation has no GET for a single task. Combine only the update and destroy mixins, or limit the allowed methods. Docs: [mixins](https://www.django-rest-framework.org/api-guide/generic-views/#mixins).
- **PATCH:** only board members. Changing `board` isn't allowed. The response has no `board` and no `comments_count`.
- **Gotcha for PATCH validation:** the board comes from the existing task, not from the request, so the create validation can't be reused unchanged.
- **DELETE:** only the task's creator or the board owner. `created_by` can be empty after a user is deleted, so handle that case.

### 7. Models and admin

- Add `__str__` to each model, and `verbose_name` and `ordering` in `Meta` where useful.
- Register Board, Task and Comment in their `admin.py`.
- Docs: [`__str__`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#str), [Meta options](https://docs.djangoproject.com/en/6.1/ref/models/options/), [admin](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#the-register-decorator).

### 8. Clean code

- **Long functions:** move validation out of views and into serializers, such as the duplicate-email check and the email format check. Views then stay short.
- **Cleanup:** remove commented-out code and unused imports. Group imports as standard library, third-party, then local.
- **Style:** fix PEP8 issues and add docstrings. Run flake8 locally to find line-length, whitespace and end-of-file issues.
- Docs: [PEP 8](https://peps.python.org/pep-0008/), [PEP 257](https://peps.python.org/pep-0257/), [flake8](https://flake8.pycqa.org/en/latest/).

### 9. Tests (95% coverage)

- Write API tests for every endpoint and every documented status code (200, 201, 204, 400, 401, 403, 404). Do this after the code is final.
- Measure with coverage.py.
- Docs: [DRF testing](https://www.django-rest-framework.org/api-guide/testing/), [Django testing](https://docs.djangoproject.com/en/6.1/topics/testing/overview/), [coverage with Django](https://docs.djangoproject.com/en/6.1/topics/testing/advanced/#integration-with-coverage-py).

### 10. Repository

- Add a `.gitignore` for the database, `__pycache__`, `.DS_Store`, your virtual environment and any secrets.
- Write an English `README.md` with setup, migrate, run, how to authenticate (`Authorization: Token ...`) and any special decisions, such as the owner-as-member rule.
- Re-check `requirements.txt` once the tests are in.
- Docs: [gitignore](https://git-scm.com/docs/gitignore), [Python .gitignore template](https://github.com/github/gitignore/blob/main/Python.gitignore), [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes).

### 11. Final check

- Compare every response with the documentation: field names, field order, nesting and status codes.
