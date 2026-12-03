# Kanmind: Board and Task Endpoints To-Do List

Ordered tasks to finish the board and task endpoints, with the relevant documentation for each.

## Boards

### 1. Finish `GET /api/boards/{board_id}/`

- Add the URL with a `<int:pk>` part and test the 401, 403 and 404 cases.
- Combine the permissions with AND (`IsAuthenticated` and `IsOwnerOrMember`).

Documentation:

- [Path converters](https://docs.djangoproject.com/en/6.1/topics/http/urls/#path-converters)
- [Generic views: RetrieveUpdateDestroyAPIView](https://www.django-rest-framework.org/api-guide/generic-views/#retrieveupdatedestroyapiview)
- [Permissions](https://www.django-rest-framework.org/api-guide/permissions/)

### 2. `DELETE /api/boards/{board_id}/`

- Owner only. Make the permission depend on the request method, and remove the superuser condition.

Documentation:

- [Custom permissions](https://www.django-rest-framework.org/api-guide/permissions/#custom-permissions)
- [Status codes](https://www.django-rest-framework.org/api-guide/status-codes/)

### 3. `PATCH /api/boards/{board_id}/`

- Accept `title` and `members` (a list of ids), and remove members that aren't listed.
- Return the different response shape (`owner_data`, `members_data`).
- Decide whether to use a second serializer for PATCH (`get_serializer_class`).

Documentation:

- [Partial updates](https://www.django-rest-framework.org/api-guide/serializers/#partial-updates)
- [Saving instances (`update()`)](https://www.django-rest-framework.org/api-guide/serializers/#saving-instances)
- [`set()` on a many-to-many relation](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager.set)
- [`get_serializer_class`](https://www.django-rest-framework.org/api-guide/generic-views/#get_serializer_classself)
- [`to_representation`](https://www.django-rest-framework.org/api-guide/serializers/#to_representationself-instance)

### 4. `GET /api/email-check/?email=...`

- Custom view that reads the query parameter and returns the user, a 400 for a missing or badly formatted email, and a 404 if not found.

Documentation:

- [APIView](https://www.django-rest-framework.org/api-guide/views/)
- [`request.query_params`](https://www.django-rest-framework.org/api-guide/requests/#query_params)
- [Exceptions (`NotFound`, `ValidationError`)](https://www.django-rest-framework.org/api-guide/exceptions/)

## Tasks

### 5. `POST /api/tasks/` (complete it)

- Only members of the board may create tasks. Assignee and reviewer must be members of that board.
- A board that doesn't exist should give a 404 (DRF's default for an invalid id is a 400, so check how to handle this).

Documentation:

- [Validators and `validate()`](https://www.django-rest-framework.org/api-guide/serializers/#validation)
- [Object-level validation](https://www.django-rest-framework.org/api-guide/serializers/#object-level-validation)
- [`get_object_or_404`](https://www.django-rest-framework.org/api-guide/generic-views/#get_object_or_404)

### 6. `GET /api/tasks/reviewing/`

- The same pattern as `assigned-to-me`, using the `reviewer` relation (`related_name='reviewing'`).

Documentation:

- [Filtering against the current user](https://www.django-rest-framework.org/api-guide/filtering/#filtering-against-the-current-user)

### 7. `PATCH /api/tasks/{task_id}/`

- Only board members; changing `board` is not allowed.
- Assignee and reviewer must be board members.
- The response has no `board` and no `comments_count`.

Documentation:

- [Partial updates](https://www.django-rest-framework.org/api-guide/serializers/#partial-updates)
- [Field-level validation](https://www.django-rest-framework.org/api-guide/serializers/#field-level-validation)

### 8. `DELETE /api/tasks/{task_id}/`

- Only the task creator or the board owner. Write a permission class for it.

Documentation:

- [Custom permissions](https://www.django-rest-framework.org/api-guide/permissions/#custom-permissions)

## Leftover and final checks

### 9. Small leftover

- Remove `username` from the registration response.

### 10. Test all of it

- Check the status codes (200, 201, 204, 400, 401, 403, 404) for every endpoint.

Documentation:

- [Testing](https://www.django-rest-framework.org/api-guide/testing/)
