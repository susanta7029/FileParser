from django.urls import path
from . import views

urlpatterns = [
    path('files', views.UploadFileView.as_view(), name='upload-file'),
    path('files/', views.ListFilesView.as_view(), name='list-files'),
    path('files/<uuid:file_id>/progress', views.FileProgressView.as_view(), name='file-progress'),
    path('files/<uuid:file_id>', views.FileDetailView.as_view(), name='file-detail'),
]
