import os
import uuid
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.responses import JSONResponse
from sse_starlette.sse import EventSourceResponse
from pathlib import Path
from . import crud, parser, progress
from .database import engine, get_session

# Ensure uploads dir exists
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True, parents=True)

# init DB
crud.init_db()

app = FastAPI(title="FileParser API")


@app.post("/files")
async def upload_file(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    filename = file.filename
    save_path = UPLOAD_DIR / f"{file_id}_{filename}"

    # stream save to disk to support large files
    with open(save_path, "wb") as out_f:
        while True:
            chunk = await file.read(1024 * 1024)
            if not chunk:
                break
            out_f.write(chunk)

    rec = crud.create_file_record(filename, str(save_path))
    # set initial progress and status
    progress.tracker.set_progress(rec.id, 5)
    progress.tracker.set_status(rec.id, "uploading")

    # schedule background parse
    background_tasks.add_task(parser.parse_csv_background, rec.id, str(save_path))

    return {"id": rec.id, "filename": rec.filename, "status": rec.status, "created_at": rec.created_at}


@app.get("/files")
def list_files():
    items = crud.list_files()
    return [{"id": r.id, "filename": r.filename, "status": r.status, "created_at": r.created_at} for r in items]


@app.get("/files/{file_id}/progress")
def file_progress(file_id: str):
    rec = crud.get_file_record(file_id)
    if not rec:
        raise HTTPException(status_code=404, detail="File not found")
    return {"file_id": file_id, "status": progress.tracker.get_status(file_id), "progress": progress.tracker.get_progress(file_id)}


@app.get("/files/{file_id}")
def get_file_content(file_id: str):
    rec = crud.get_file_record(file_id)
    if not rec:
        raise HTTPException(status_code=404, detail="File not found")
    if rec.status != "ready" or rec.parsed_json is None:
        return JSONResponse(status_code=202, content={"message": "File upload or processing in progress. Please try again later."})
    # parsed_json stored as repr(rows); return eval-safe via literal_eval would be safer but keep simple
    return {"content": rec.parsed_json}


@app.delete("/files/{file_id}")
def delete_file(file_id: str):
    rec = crud.get_file_record(file_id)
    if not rec:
        raise HTTPException(status_code=404, detail="File not found")
    # remove disk file
    try:
        os.remove(rec.filepath)
    except Exception:
        pass
    crud.delete_file_record(file_id)
    # clear progress
    progress.tracker.set_progress(file_id, 0)
    progress.tracker.set_status(file_id, "deleted")
    return {"message": "deleted"}


@app.get("/files/{file_id}/events")
def progress_events(file_id: str):
    rec = crud.get_file_record(file_id)
    if not rec:
        raise HTTPException(status_code=404, detail="File not found")

    async def event_generator():
        last = -1
        while True:
            status = progress.tracker.get_status(file_id)
            pct = progress.tracker.get_progress(file_id)
            if pct != last:
                yield {"event": "progress", "data": {"file_id": file_id, "status": status, "progress": pct}}
                last = pct
            if status in ("ready", "failed", "deleted") and pct >= 100:
                break
            await asyncio.sleep(0.5)

    return EventSourceResponse(event_generator())
