from sqlmodel import select
from .models import FileRecord
from .database import get_session
from typing import List, Optional


def init_db():
    from sqlmodel import SQLModel
    from .database import engine
    SQLModel.metadata.create_all(engine)


def create_file_record(filename: str, filepath: str) -> FileRecord:
    with get_session() as sess:
        rec = FileRecord(filename=filename, filepath=filepath)
        sess.add(rec)
        sess.commit()
        sess.refresh(rec)
        return rec


def get_file_record(file_id: str) -> Optional[FileRecord]:
    with get_session() as sess:
        return sess.get(FileRecord, file_id)


def list_files() -> List[FileRecord]:
    with get_session() as sess:
        return sess.exec(select(FileRecord).order_by(FileRecord.created_at)).all()


def update_status(file_id: str, status: str, progress: int = None):
    with get_session() as sess:
        rec = sess.get(FileRecord, file_id)
        if not rec:
            return None
        rec.status = status
        if progress is not None:
            rec.parsed_json = rec.parsed_json  # no-op, kept for explicitness
        sess.add(rec)
        sess.commit()
        sess.refresh(rec)
        return rec


def save_parsed_json(file_id: str, parsed_json: str):
    with get_session() as sess:
        rec = sess.get(FileRecord, file_id)
        if not rec:
            return None
        rec.parsed_json = parsed_json
        rec.status = "ready"
        sess.add(rec)
        sess.commit()
        sess.refresh(rec)
        return rec


def delete_file_record(file_id: str):
    with get_session() as sess:
        rec = sess.get(FileRecord, file_id)
        if not rec:
            return False
        sess.delete(rec)
        sess.commit()
        return True
