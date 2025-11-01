from django.urls import path

from book.views import CSVUploaderAPIView, TaskStatusView

urlpatterns = [
    path('upload-csv/', CSVUploaderAPIView.as_view(), name='csv-upload'),
    path('task-status/<task_id>/', TaskStatusView.as_view(), name='task-status')
]