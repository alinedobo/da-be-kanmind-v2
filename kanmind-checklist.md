# Kanmind Backend – Project Checklist (v3)

> Part A: endpoints from the API documentation. Part B: Definition of Done (DoD) and conventions.
> Status is based on the code and information shared in the chat. Items marked "(not verified)" could not be checked.

---

# Part A: Endpoints

## 1. Models

### Board
- [x] `title`, `owner` (FK to User), `members` (M2M to User)

### Task
- [x] `board` (FK to Board, `related_name='tasks'`)
- [x] `title`, `description`
- [x] `status` with 4 options: `to-do`, `in-progress`, `review`, `done`
- [x] `priority`: `low`, `medium`, `high`
- [x] `assignee` (FK to User, optional)
- [x] `reviewer` (FK to User, optional)
- [x] `due_date` (date, optional)
- [x] `created_by` (FK to User)

### Comment
- [ ] `task` (FK to Task, with `related_name`), `author` (FK to User), `content`, `created_at`

### User
- [x] `fullname` stored (in `first_name`)
- [x] Unique emails

## 2. Authentication
- [x] Token authentication set up
- [x] `POST /api/registration/`
  - [ ] Remove `username` from the response (not in the documentation)
- [x] `POST /api/login/`

## 3. Boards
- [ ] `GET /api/boards/` (in progress)
  - [x] `id`, `title`, `owner_id`, `member_count`, `ticket_count`, `tasks_to_do_count`, `tasks_high_prio_count`
  - [ ] Only boards where the user is owner or member
  - [ ] Status: 200 / 401 / 500
- [ ] `POST /api/boards/` (in progress)
  - [x] Body: `title`, `members` (list of ids); owner = logged-in user
  - [x] Response contains all count fields
  - [ ] Status: 201 / 400 / 401 / 500
- [ ] `GET /api/boards/{board_id}/`
  - [ ] `id`, `title`, `owner_id`, `members` (objects), `tasks` (list of task objects)
  - [ ] Permission: owner or member
  - [ ] Status: 200 / 401 / 403 / 404 / 500
- [ ] `PATCH /api/boards/{board_id}/`
  - [ ] Body: `title`, `members`; members not in the list are removed
  - [ ] Response: `id`, `title`, `owner_data`, `members_data`
  - [ ] Permission: owner or member
  - [ ] Status: 200 / 400 / 401 / 403 / 404 / 500
- [ ] `DELETE /api/boards/{board_id}/`
  - [ ] Only the owner; tasks and comments are deleted too
  - [ ] Status: 204 / 401 / 403 / 404 / 500
- [ ] `GET /api/email-check/?email=...`
  - [ ] Response: the user (`id`, `email`, `fullname`)
  - [ ] Status: 200 / 400 / 401 / 404 / 500

## 4. Tasks
- [ ] `GET /api/tasks/assigned-to-me/` (in progress)
  - [x] `get_queryset()` returns the user's assigned tasks; `IsAuthenticated`
  - [x] `assignee` and `reviewer` as nested read-only objects (`id`, `email`, `fullname`)
  - [ ] Explicit field list: `id`, `board`, `title`, `description`, `status`, `priority`, `assignee`, `reviewer`, `due_date`, `comments_count`
  - [ ] Status: 200 / 401 / 500
- [ ] `GET /api/tasks/reviewing/`
- [ ] `POST /api/tasks/` (in progress)
  - [x] `created_by` set to the logged-in user
  - [ ] Body: `board`, `title`, `description`, `status`, `priority`, `assignee_id`, `reviewer_id`, `due_date`
  - [ ] Validate status and priority; assignee and reviewer must be board members; both optional
  - [ ] Permission: board member
  - [ ] Status: 201 / 400 / 401 / 403 / 404 / 500
- [ ] `PATCH /api/tasks/{task_id}/`
  - [ ] Partial update; changing `board` not allowed
  - [ ] Assignee and reviewer must be board members
  - [ ] Response without `board` and `comments_count`
  - [ ] Status: 200 / 400 / 401 / 403 / 404 / 500
- [ ] `DELETE /api/tasks/{task_id}/`
  - [ ] Only task creator or board owner
  - [ ] Status: 204 / 400 / 401 / 403 / 404 / 500

## 5. Comments
- [ ] `GET /api/tasks/{task_id}/comments/` (oldest first; `author` as full name text; board members only)
- [ ] `POST /api/tasks/{task_id}/comments/` (`content` not empty; author = logged-in user)
- [ ] `DELETE /api/tasks/{task_id}/comments/{comment_id}/` (only the comment's author)

## 6. Permissions and General
- [ ] All endpoints except registration and login need a logged-in user (401)
- [ ] Custom permissions: board member or owner, owner only, task creator or board owner, comment author
- [ ] 403 for "not allowed", 404 for "does not exist"

---

# Part B: Definition of Done and Conventions

## 7. General

### Endpoints
- [ ] All endpoints are built according to the documentation
- [ ] Test coverage of at least 95% with the PM tests

### Clean code and documentation
- [ ] Every function/method does one thing and has at most 14 lines
- [ ] No commented-out code or `print()` statements remain (there is still commented-out code, for example in the serializers and views)
- [ ] Code is [PEP 8](https://peps.python.org/pep-0008/) compliant
- [ ] Code is documented/commented (docstrings)

### GitHub repository
- [ ] Meaningful `README.md` with everything needed to start the project, including any special notes
- [ ] The `README.md` is written in English
- [ ] Backend is in its own repository, without the frontend (not verified)
- [ ] Complete `requirements.txt` (not verified)
- [ ] Database is not uploaded to GitHub (not verified, check `.gitignore`)

## 8. Conventions

### Project and app structure
- [ ] Project folder (with `settings.py`, `urls.py`, `wsgi.py`) is named `core` (not verified)
- [x] Apps have descriptive names (`boards_app`, `task_app`, `user_auth_app`)
- [x] Each app has an `api/` folder with `serializers.py`, `views.py`, `urls.py`
- [ ] Each app that needs it has a `permissions.py` inside `api/`
- [ ] Admin interface is usable (models registered) (not verified)

### Models
- [x] Class names in PascalCase, fields in snake_case
- [ ] `__str__` method on each model; `verbose_name`, `verbose_name_plural`, `ordering` in `Meta` where useful
- [x] No logic in models
- [x] Relations use `related_name` and `on_delete`

### Serializers
- [x] `ModelSerializer` used for CRUD serialization
- [ ] Fields listed explicitly, no `'__all__'` (`TaskSerializer` still uses it)
- [ ] Fields named in the desired order
- [ ] Extra validation with `validate_<field>()` or `validate()` where needed

### Views
- [x] `ModelViewSet` for standard CRUD, `APIView` for custom endpoints, `GenericAPIView` where fitting
- [x] `queryset` and `serializer_class` are class properties
- [ ] `get_queryset()` used for dynamic querysets (done for `assigned-to-me`, still open for boards)
- [x] Permissions declared with `permission_classes = [...]`

### URLs
- [x] Resource-oriented routes (`/api/boards/42/`, not action names)
- [x] Each app has its own URL file
- [x] Main project routing includes all app URL files

### Permissions and auth
- [ ] Each app has its own `permissions.py` where needed
- [ ] Permissions combined logically (e.g. `IsAuthenticated & IsOwner`)
- [x] No open endpoints without a reason (only registration and login use `AllowAny`)

## 9. Best Practices
- [ ] Imports grouped and sorted: 1. standard library, 2. third-party, 3. local modules
- [ ] Clear separation of responsibilities: models = structure, serializers = validation and transformation, views = API logic, permissions = access control
- [ ] HTTP status codes used correctly and tested:

| Purpose | Status code |
|---|---|
| Object created | 201 CREATED |
| No content returned | 204 NO CONTENT |
| Validation error | 400 BAD REQUEST |
| Permission missing | 403 FORBIDDEN |
| Object not found | 404 NOT FOUND |
