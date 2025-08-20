import uuid
from django.db import models


def gen_uuid():
    return uuid.uuid4()


class FileRecord(models.Model):
    STATUS_CHOICES = [
        ('uploading', 'Uploading'),
        ('processing', 'Processing'),
        ('ready', 'Ready'),
        ('failed', 'Failed'),
    ]

    id = models.UUIDField(primary_key=True, default=gen_uuid, editable=False)
    filename = models.CharField(max_length=512)
    file = models.FileField(upload_to='uploads/')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='uploading')
    created_at = models.DateTimeField(auto_now_add=True)
    parsed_json = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"{self.filename} ({self.id})"
