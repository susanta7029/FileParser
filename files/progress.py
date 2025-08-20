from threading import Lock
from typing import Dict

class ProgressTracker:
    def __init__(self):
        self._progress: Dict[str, int] = {}
        self._status: Dict[str, str] = {}
        self._lock = Lock()

    def set(self, file_id: str, status: str = None, progress: int = None):
        with self._lock:
            if status is not None:
                self._status[str(file_id)] = status
            if progress is not None:
                self._progress[str(file_id)] = max(0, min(100, int(progress)))

    def get_status(self, file_id: str) -> str:
        with self._lock:
            return self._status.get(str(file_id), 'uploading')

    def get_progress(self, file_id: str) -> int:
        with self._lock:
            return int(self._progress.get(str(file_id), 0))

tracker = ProgressTracker()
