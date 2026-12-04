# KanMind – Progress Report v2 and Open Tasks

Basis: your zip from 2026-12-04, compared with `kanmind_endpoint_documentation.pdf` and the Definition of Done checklist.
Ignored as requested: test coverage. Function limit used: 20 lines.

> I could not run the project (Django is not installed in my sandbox, no package installs). Everything below comes from reading the code, so please confirm each finding with a quick request in Postman or the browsable API.

---

## 1. Progress

| Area | Done |
|---|---|
| Endpoints (16 total) | about 80 % |
| Definition of Done (clean code, models, admin, README) | about 35 % |
| **Whole project (tests excluded)** | **about 70 %** |

### What is new since the last report
- Comment model and migration `0008_comment`.
- Comments GET and POST (view, serializer, ordering by `created_at`).
- Task PATCH and DELETE with per-method permissions (`get_permissions`).
- Shared permissions in `core/permissions.py` using `get_board()` on Board, Task and Comment.
- Board PATCH now accepts `members`.
- Task URLs use `task_id`.

---

## 2. Endpoint status

| # | Endpoint | Status | Note |
|---|---|---|---|
| 1 | POST `/api/registration/` | Fix needed | Missing `email` probably gives a 500 instead of a 400 (see bug 3) |
| 2 | POST `/api/login/` | Done | |
| 3 | GET `/api/boards/` | Done | |
| 4 | POST `/api/boards/` | Done | |
| 5 | GET `/api/boards/{id}/` | Fix needed | Tasks in the response lack `comments_count` |
| 6 | PATCH `/api/boards/{id}/` | Done | `members` works now |
| 7 | DELETE `/api/boards/{id}/` | Fix needed | A board member (not owner) can delete the board (see bug 2) |
| 8 | GET `/api/email-check/` | Done | 400, 404 and 200 as documented |
| 9 | GET `/api/tasks/assigned-to-me/` | Fix needed | Missing `comments_count` |
| 10 | GET `/api/tasks/reviewing/` | Fix needed | Missing `comments_count` |
| 11 | POST `/api/tasks/` | Fix needed | Missing `comments_count` in the response |
| 12 | PATCH `/api/tasks/{id}/` | Done | Response has no `board` and no `comments_count`, as documented |
| 13 | DELETE `/api/tasks/{id}/` | Done | Creator or board owner. Works because DRF 3.14+ checks `has_permission` for both sides of `\|` |
| 14 | GET `/api/tasks/{id}/comments/` | Fix needed | Wrong permission class (see bug 1) |
| 15 | POST `/api/tasks/{id}/comments/` | Fix needed | Same permission problem |
| 16 | DELETE `/api/tasks/{id}/comments/{comment_id}/` | Missing | No route and no view yet |

Totals: 7 done, 8 need a small fix, 1 missing.

---

## 3. Bugs found (fix these first)

1. **Comments are open to every logged-in user.**
   `TaskCommentsView` (`task_app/api/views.py`, line 44) uses `CanCreateTask`. That class reads `board` from the request body. Comment requests have no `board`, so it returns `True` for everyone. The class you wrote for this, `CanCommentTask`, exists but is not imported or used. Result: a user who is not on the board gets 200 or 201 instead of 403.

2. **Board members can delete a board.**
   `IndividualBoard` (`boards_app/api/views.py`, line 25) uses one permission for all methods: owner or member. The documentation says DELETE is owner only (403 otherwise). Your old `IsOwnerOrMember` handled this, but it is no longer used. The same `get_permissions()` idea you used for tasks applies here.

3. **Registration without `email` probably returns 500.**
   Django's `User.email` is optional, so the ModelSerializer does not require it. In `save()` the line `self.validated_data['email']` then raises a `KeyError`. The documentation expects 400.

4. **`comments_count` is missing everywhere it is documented.**
   It belongs in `TaskSerializer` and `BoardTaskSerializer` (covers endpoints 5, 9, 10, 11). It must not be added to `TaskPatchingSerializer`, because the PATCH response in the documentation does not have it.

5. **DELETE comment endpoint does not exist** (endpoint 16).

---

## 4. Definition of Done check

| Item | Status | Detail |
|---|---|---|
| All endpoints per documentation | Open | See section 2 |
| Max 20 lines per function | 2 over | `EmailCheckView.get` = 26 lines, `CustomLoginSerializer.validate` = 21 lines |
| No commented-out code or `print()` | Open | `task_app/api/urls.py` line 5, `user_auth_app/api/urls.py` line 9, `boards_app/api/permissions.py` line 6. No `print()` found. |
| PEP8 | Not checked | No linter in my sandbox. Visible issues: missing newline at end of file, `as_view() ,`, trailing spaces, missing blank lines. Run `pycodestyle` or `flake8` locally. |
| Code documented | Open | No docstrings in any app file |
| README.md (English) | Open | Not in the zip |
| Own backend repo, no database on GitHub | OK per you | `.gitignore` exists. Check that it covers `db.sqlite3`, `__pycache__`, `.DS_Store`, your venv (the zip contains `.DS_Store` and `__MACOSX`). |
| `requirements.txt` | OK | Django, DRF, cors-headers, asgiref, sqlparse |
| Project named `core`, apps with suffix, `api/` folder | OK | |
| Admin usable | Open | `admin.py` is empty in all apps |
| Models: `__str__`, Meta options | Open | Board, Task, Comment have neither |
| Models: `related_name`, `on_delete` | OK | |
| Models: no logic | Check | `get_board()` helpers are tiny, but the checklist says "no logic in models". Decide if you keep them. |
| Serializers: ModelSerializer, explicit fields, `validate` | OK | |
| Views: `queryset`/`serializer_class`, `get_queryset`, `permission_classes` | OK | |
| URLs: own file per app, central routing in core | OK | Detail route name `for-review` is used twice |
| Permissions combined with `&` and `\|` | OK | |
| No open endpoints without reason | OK | Only registration and login are `AllowAny` |
| Imports grouped and sorted | Open | See unused imports below |

### Unused imports
- `boards_app/api/views.py`: `IsOwnerOrMember`, `AllowAny`, `Count`
- `boards_app/api/serializers.py`: `TaskSerializer`
- `boards_app/api/permissions.py`: `SAFE_METHODS`
- `task_app/models.py`: `SET_NULL`, `CASCADE`
- `task_app/api/views.py`: `Comment`
- `user_auth_app/api/serializers.py`: `Token`, `AuthTokenSerializer`
- `user_auth_app/api/urls.py`: `obtain_auth_token`

---

## 5. Open tasks in order

### A. Endpoint fixes
1. Use `CanCommentTask` in `TaskCommentsView` and import it (bug 1).
2. Make DELETE on a board owner-only with `get_permissions()` in `IndividualBoard` (bug 2). Afterwards remove the unused `IsOwnerOrMember` class.
3. Make `email` required in registration so a missing email returns 400 (bug 3).
4. Add `comments_count` to `TaskSerializer` and `BoardTaskSerializer`, not to `TaskPatchingSerializer` (bug 4).
5. Build the DELETE comment endpoint (bug 5):
   - route `<int:task_id>/comments/<int:comment_id>/`
   - only the comment author may delete (403 otherwise)
   - 404 if the task or the comment does not exist, or the comment belongs to another task
6. Test every endpoint once for 200/201/204, 400, 401, 403 and 404 against the documentation.

### B. Definition of Done cleanup
7. Shorten `EmailCheckView.get` (26 lines) and `CustomLoginSerializer.validate` (21 lines) to 20 lines or less.
8. Remove the commented-out code (3 places, section 4).
9. Remove the unused imports (list above), then group and sort the imports in every file: standard library, third party, local.
10. Rename the second `for-review` route name (the task detail route) to a unique name.
11. Add `__str__` and Meta options to Board, Task and Comment.
12. Register Board, Task and Comment in the admin.
13. Add docstrings and short comments to classes and methods.
14. Run a PEP8 check and fix what it reports.
15. Write the English `README.md`: what the project is, setup (venv, `pip install -r requirements.txt`, `migrate`, `runserver`), token authentication, endpoint overview, special rules (for example: assignee and reviewer must be board members, owner counts only if also a member).
16. Check `.gitignore` (see section 4).

### C. Decisions for you
- Keep the `get_board()` helpers in the models, or move that logic out (checklist: no logic in models)?
- PATCH on a task with a `board` field is silently ignored today (200). The documentation says changing the board is not allowed. Keep ignoring, or return 400?

### D. Later
17. Tests with at least 95 % coverage (ignored for now).

---

Sources: [DRF 3.14 release announcement](https://browniebroke-drf.readthedocs.io/en/latest/community/3.14-announcement/) (OR-ed permissions check both `has_permission` and `has_object_permission`).
