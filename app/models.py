from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid


def gen_uuid():
    return str(uuid.uuid4())


class FileRecord(SQLModel, table=True):
    id: str = Field(default_factory=gen_uuid, primary_key=True, nullable=False)
    filename: str
    filepath: str
    status: str = Field(default="uploading")  # uploading, processing, ready, failed
    created_at: datetime = Field(default_factory=datetime.utcnow)
    parsed_json: Optional[str] = None
