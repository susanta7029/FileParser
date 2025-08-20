from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import get_object_or_404
from .models import FileRecord
from .serializers import FileRecordSerializer, ParsedContentSerializer
from .parser import start_parse_async
from .progress import tracker


class UploadFileView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, format=None):
        uploaded = request.FILES.get('file')
        if not uploaded:
            return Response({'detail': 'file field required'}, status=status.HTTP_400_BAD_REQUEST)
        rec = FileRecord.objects.create(filename=uploaded.name, file=uploaded, status='uploading')
        tracker.set(str(rec.id), status='uploading', progress=5)
        # start background parse
        start_parse_async(rec.id)
        serializer = FileRecordSerializer(rec)
        return Response(serializer.data)

    def get(self, request, format=None):
        """Allow GET on /api/files (no trailing slash) by delegating to ListFilesView."""
        return ListFilesView().get(request)


class ListFilesView(APIView):
    def get(self, request):
        qs = FileRecord.objects.all().order_by('-created_at')
        serializer = FileRecordSerializer(qs, many=True)
        return Response(serializer.data)


class FileProgressView(APIView):
    def get(self, request, file_id):
        rec = get_object_or_404(FileRecord, pk=file_id)
        return Response({'file_id': str(rec.id), 'status': tracker.get_status(file_id), 'progress': tracker.get_progress(file_id)})


class FileDetailView(APIView):
    def get(self, request, file_id):
        rec = get_object_or_404(FileRecord, pk=file_id)
        if rec.status != 'ready' or rec.parsed_json is None:
            return Response({'message': 'File upload or processing in progress. Please try again later.'}, status=202)
        return Response({'content': rec.parsed_json})

    def delete(self, request, file_id):
        rec = get_object_or_404(FileRecord, pk=file_id)
        # delete file from storage
        rec.file.delete(save=False)
        rec.delete()
        tracker.set(str(file_id), status='deleted', progress=0)
        return Response({'message': 'deleted'})
