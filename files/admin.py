from django.contrib import admin
from .models import FileRecord

@admin.register(FileRecord)
class FileRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'filename', 'status', 'created_at')
    readonly_fields = ('id', 'created_at')
