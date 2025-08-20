from threading import Lock
from typing import Dict


class ProgressTracker:
    def __init__(self):
        self._progress: Dict[str, int] = {}
        self._status: Dict[str, str] = {}
        self._lock = Lock()

    def set_progress(self, file_id: str, value: int):
        with self._lock:
            self._progress[file_id] = max(0, min(100, int(value)))

    def get_progress(self, file_id: str) -> int:
        with self._lock:
            return int(self._progress.get(file_id, 0))

    def set_status(self, file_id: str, status: str):
        with self._lock:
            self._status[file_id] = status

    def get_status(self, file_id: str) -> str:
        with self._lock:
            return self._status.get(file_id, "uploading")


tracker = ProgressTracker()
