# Kanmind Backend – Implementation Checklist (updated)

> Based on what was shared in the chat, not on the GitHub repository (it could not be opened).
> Items marked "(in progress)" were started but not confirmed as finished.

## 1. Models

### Board
- [x] `title`, `owner` (FK to User), `members` (M2M to User)

### Task
- [x] `board` (FK to Board, `related_name='tasks'`)
- [x] `title`, `description`
- [x] `status` (TextChoices) and `priority` (TextChoices)
  - [ ] Check that `status` has all 4 options: `to-do`, `in-progress`, `review`, `done`
- [x] `assignee` (FK to User, optional, `SET_NULL`)
- [x] `reviewer` (FK to User, optional, own `related_name`)
- [x] `due_date` (date)
- [ ] `created_by` (FK to User)

### Comment
- [ ] `task` (FK to Task, with `related_name`), `author` (FK to User), `content`, `created_at`

### User
- [x] `fullname` stored (in `first_name`)
- [x] Unique emails

## 2. Authentication
- [x] Token authentication set up
- [x] `POST /api/registration/`
- [x] `POST /api/login/`

## 3. Boards
- [ ] `GET /api/boards/` (in progress)
  - [x] `id`, `title`, `owner_id`, `member_count`
  - [ ] `ticket_count`, `tasks_to_do_count`, `tasks_high_prio_count`
  - [ ] Only boards where the user is owner or member
  - [ ] Status: 200 / 401 / 500
- [ ] `POST /api/boards/` (in progress)
  - [x] Body: `title`, `members` (list of ids); owner = logged-in user
  - [ ] Response contains all count fields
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
  - [x] View with `get_queryset()` returning the user's assigned tasks, `IsAuthenticated`
  - [x] `assignee` and `reviewer` as nested read-only objects
  - [x] User objects show `id`, `email`, `fullname` (no username)
  - [ ] Explicit field list: `id`, `board`, `title`, `description`, `status`, `priority`, `assignee`, `reviewer`, `due_date`, `comments_count`
  - [ ] Status: 200 / 401 / 500
- [ ] `GET /api/tasks/reviewing/`
- [ ] `POST /api/tasks/`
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
