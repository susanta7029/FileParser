import time
import sys
from pathlib import Path
import httpx

# Configuration
SERVER = "http://127.0.0.1:8000"
UPLOAD_ENDPOINT = f"{SERVER}/api/files"
PROGRESS_ENDPOINT = lambda fid: f"{SERVER}/api/files/{fid}/progress"
CONTENT_ENDPOINT = lambda fid: f"{SERVER}/api/files/{fid}"

# Default file: prefer an existing sample in uploads or desktop example
DEFAULT_PATHS = [
    Path("uploads/tmpdr0d7s5h.csv"),
    Path("uploads/uploads/tmpdr0d7s5h.csv"),
    Path("C:/Users/susan/Desktop/example.csv"),
]


def find_file():
    for p in DEFAULT_PATHS:
        if p.exists():
            return p
    print("No default sample file found. Provide a path as first arg.")
    sys.exit(1)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else find_file()
    print(f"Uploading: {path}")

    with httpx.Client(timeout=60) as client:
        with open(path, "rb") as f:
            files = {"file": (path.name, f, "text/csv")}
            r = client.post(UPLOAD_ENDPOINT, files=files)
        r.raise_for_status()
        data = r.json()
        fid = data.get("id")
        print("Upload response:", data)

        # Poll progress
        while True:
            p = client.get(PROGRESS_ENDPOINT(fid))
            p.raise_for_status()
            pj = p.json()
            print("Progress:", pj)
            if pj.get("status") == "ready" and pj.get("progress", 0) >= 100:
                break
            if pj.get("status") == "failed":
                print("Processing failed")
                return
            time.sleep(1)

        # Fetch parsed content
        c = client.get(CONTENT_ENDPOINT(fid))
        print("Content response status:", c.status_code)
        print("Content:", c.json())


if __name__ == '__main__':
    main()
