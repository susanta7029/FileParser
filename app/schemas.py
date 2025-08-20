from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime


class FileCreateResp(BaseModel):
    id: str
    filename: str
    status: str
    created_at: datetime

    class Config:
        orm_mode = True


class FileProgress(BaseModel):
    file_id: str
    status: str
    progress: int


class MessageResp(BaseModel):
    message: str


class ParsedContentResp(BaseModel):
    content: Optional[Any]
