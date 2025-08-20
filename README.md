# FileParser

FastAPI backend for uploading, parsing, and retrieving files with progress tracking and SSE progress updates.

## Quick setup (Windows PowerShell)

1. Open PowerShell in `c:\Users\susan\Desktop\FileParser`
2. python -m venv venv
3. .\venv\Scripts\Activate.ps1
4. pip install -r requirements.txt
5. uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

## APIs

- POST /files
  - multipart form field `file`
  - Returns created file metadata (id, filename, status)

- GET /files
  - List all uploaded files (id, filename, status, created_at)

- GET /files/{file_id}/progress
  - Returns `{ file_id, status, progress }`

- GET /files/{file_id}
  - If parsed: returns parsed JSON content
  - If processing: 202 with message

Examples and quick testing
--------------------------

The project exposes the API at `http://127.0.0.1:8000/api/` after you run the development server.

Use `curl.exe` on Windows (PowerShell) to test endpoints. Examples below assume the server is running.

Upload a CSV (returns JSON with `id`):

```powershell
curl.exe -F "file=@C:\Users\susan\Desktop\example.csv" http://127.0.0.1:8000/api/files
```

Sample upload response:

```json
{"id":"75bb2259-ef6a-48a1-9229-95aff41b73de","filename":"example.csv","file":"/media/uploads/example.csv","status":"uploading","created_at":"2025-08-20T20:29:43.909874Z"}
```

Poll upload/processing progress:

```powershell
curl.exe http://127.0.0.1:8000/api/files/<file_id>/progress
```

Sample progress response:

```json
{"file_id":"75bb...","status":"processing","progress":42}
```

Get parsed content (when ready):

```powershell
curl.exe http://127.0.0.1:8000/api/files/<file_id>
```

If processing is still in-progress you'll get HTTP 202 and a message:

```json
{"message":"File upload or processing in progress. Please try again later."}
```

If parsing completed you will get the parsed rows:

```json
{"content":[{"a":"1","b":"2"},{"a":"3","b":"4"}]}
```

List all files (note trailing slash or no-slash supported):

```powershell
curl.exe http://127.0.0.1:8000/api/files/
# or
curl.exe http://127.0.0.1:8000/api/files
```

Delete a file:

```powershell
curl.exe -X DELETE http://127.0.0.1:8000/api/files/<file_id>
```

Using the included helper script
-------------------------------

There is `run_and_poll.py` which uploads a sample file and polls progress until ready. Example:

```powershell

- DELETE /files/{file_id}
```

Postman collection
------------------

A Postman collection is included as `postman_collection.json`; import it into Postman and set the `base_url` collection variable to `http://127.0.0.1:8000`.

Troubleshooting
---------------
- If you see `no such table: files_filerecord` re-run migrations:

```powershell
python manage.py makemigrations files
python manage.py migrate
```

- If parsing never finishes check the server console for errors (background thread exceptions are logged there).

Next steps (optional)
---------------------
- Add persistent background workers (Celery + Redis) for robustness.
- Add WebSocket/SSE for real-time progress updates.
- Add JWT authentication for protected endpoints.

  - Removes file metadata, disk file, and parsed content

- GET /files/{file_id}/events
  - SSE stream of progress updates (optional client)

## Notes

- Parser supports CSV files. Parsing runs in a background task and updates in-memory progress. For production, replace with a persistent job queue and shared progress store.
- Uploaded files are saved to `./uploads` and metadata stored in SQLite at `app/fileparser.db`.

## Example curl

Upload:

```powershell
curl -F "file=@C:\path\to\my.csv" http://localhost:8000/files
```

Check progress:

```powershell
curl http://localhost:8000/files/<file_id>/progress
```
