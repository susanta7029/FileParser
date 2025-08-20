from rest_framework import serializers
from .models import FileRecord


class FileRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileRecord
        fields = ['id', 'filename', 'file', 'status', 'created_at']


class ParsedContentSerializer(serializers.Serializer):
    content = serializers.JSONField()
