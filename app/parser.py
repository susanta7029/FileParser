import csv
import io
import asyncio
from .progress import tracker
from .crud import save_parsed_json, update_status

async def parse_csv_background(file_id: str, path: str):
    # Simulate streaming parse and update progress
    tracker.set_status(file_id, "processing")
    try:
        # Read file in async-friendly way (small delays to simulate work)
        with open(path, "rb") as f:
            content = f.read()

        # Use csv module to parse
        await asyncio.sleep(0.2)
        tracker.set_progress(file_id, 10)

        text = content.decode(errors="ignore")
        reader = csv.DictReader(io.StringIO(text))
        rows = []
        total = 0
        for i, row in enumerate(reader):
            rows.append(row)
            total += 1
            if i % 10 == 0:
                # update progress periodically
                pct = 10 + min(80, int((i / (i + 10 + 1)) * 80))
                tracker.set_progress(file_id, pct)
                await asyncio.sleep(0.01)

        # final steps
        tracker.set_progress(file_id, 95)
        # save parsed JSON text into DB via crud
        save_parsed_json(file_id, repr(rows))
        tracker.set_progress(file_id, 100)
        tracker.set_status(file_id, "ready")
    except Exception as e:
        tracker.set_status(file_id, "failed")
        tracker.set_progress(file_id, 0)
        # mark DB record as failed
        update_status(file_id, "failed")
