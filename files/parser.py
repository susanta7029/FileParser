import csv
import io
import threading
import time
from .models import FileRecord
from .progress import tracker
from django.core.files.storage import default_storage
from django.db import transaction
from pathlib import Path


def parse_file_background(file_id):
    try:
        tracker.set(str(file_id), status='processing', progress=5)
        rec = FileRecord.objects.get(pk=file_id)
        path = rec.file.path
        # read file contents (CSV)
        rows = []
        with open(path, 'rb') as f:
            data = f.read()
        text = data.decode(errors='ignore')
        reader = csv.DictReader(io.StringIO(text))
        for i, row in enumerate(reader):
            rows.append(row)
            if i % 10 == 0:
                pct = min(90, 5 + int((i + 1) * 0.5))
                tracker.set(str(file_id), progress=pct)
                time.sleep(0.01)
        tracker.set(str(file_id), progress=95)
        # save parsed JSON
        with transaction.atomic():
            rec.parsed_json = rows
            rec.status = 'ready'
            rec.save()
        tracker.set(str(file_id), progress=100)
        tracker.set(str(file_id), status='ready')
    except Exception as e:
        try:
            rec = FileRecord.objects.get(pk=file_id)
            rec.status = 'failed'
            rec.save()
        except Exception:
            pass
        tracker.set(str(file_id), status='failed')
        tracker.set(str(file_id), progress=0)


def start_parse_async(file_id):
    thread = threading.Thread(target=parse_file_background, args=(file_id,), daemon=True)
    thread.start()
    return thread
