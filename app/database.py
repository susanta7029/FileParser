from sqlmodel import create_engine, Session
from pathlib import Path

DB_FILE = Path(__file__).parent / "fileparser.db"
DATABASE_URL = f"sqlite:///{DB_FILE.as_posix()}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

def get_session():
    return Session(engine)
