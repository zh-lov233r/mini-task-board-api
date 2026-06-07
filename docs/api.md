# Mini Task Board API

The API stores data in memory and is intended for local platform testing.

## Health

`GET /health` returns:

```json
{"status": "ok"}
```

## Tasks

### Create a task

`POST /tasks`

```json
{
  "title": "Prepare release",
  "description": "Optional description",
  "priority": "high"
}
```

Priority may be `low`, `medium`, or `high`. It defaults to `medium` when
omitted. New tasks currently use `created` as their default status.

### Get a task

`GET /tasks/{task_id}`

Returns `404` when the task does not exist.

### Update task status

`PATCH /tasks/{task_id}/status`

```json
{"status": "running"}
```

Status values are not strictly validated in the initial implementation. This is
intentional so the repository can exercise a Coding Agent repair scenario.

## Comments

`POST /tasks/{task_id}/comments`

```json
{"content": "Ready for review"}
```

`GET /tasks/{task_id}/comments` lists comments for an existing task.
