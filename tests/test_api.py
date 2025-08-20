import os
import sys
import tempfile
from pathlib import Path
from django.core.management import call_command
from django.test import Client
import django

# Ensure project root is on sys.path so Django can import the project package
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fileparser_django.settings')
django.setup()

# Create migrations for the 'files' app and run migrations so DB tables exist for the test
call_command('makemigrations', 'files', '--noinput')
call_command('migrate', '--noinput')

client = Client()


def test_upload_and_progress():
    # prepare a small csv
    content = b"a,b\n1,2\n3,4\n"
    with tempfile.NamedTemporaryFile(delete=False, suffix='.csv') as tmp:
        tmp.write(content)
        tmp.flush()
        tmp_path = tmp.name

    with open(tmp_path, 'rb') as f:
        resp = client.post('/api/files', {'file': f})
    assert resp.status_code == 200
    data = resp.json()
    file_id = data['id']

    p = client.get(f'/api/files/{file_id}/progress')
    assert p.status_code == 200
    assert 'progress' in p.json()

    c = client.get(f'/api/files/{file_id}')
    assert c.status_code in (200, 202)

    l = client.get('/api/files/')
    assert l.status_code == 200

    d = client.delete(f'/api/files/{file_id}')
    assert d.status_code == 200

    os.remove(tmp_path)
