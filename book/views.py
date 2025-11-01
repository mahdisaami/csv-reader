from celery.result import AsyncResult
from django.core.files.storage import default_storage
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from book.tasks import process_csv_file


class CSVUploaderAPIView(APIView):
    def post(self, request, *args, **kwargs):
        file = request.FILES.get('file')
        if not file:
            return Response({'error': 'The file has not been sent!'}, status=status.HTTP_400_BAD_REQUEST)

        file_path = default_storage.save(f'temp/{file.name}', file)

        task = process_csv_file.delay(file_path)

        return Response({'task_id': task.id}, status=status.HTTP_202_ACCEPTED)



class TaskStatusView(APIView):
    def get(self, request, task_id):
        result = AsyncResult(task_id)

        status_map = {
            'PENDING': 'Pending',
            'STARTED': 'In Progress',
            'SUCCESS': 'Successful',
            'FAILURE': 'Failed'
        }

        response_data = {
            'task_id': task_id,
            'status': status_map.get(result.status, result.status),
        }

        if result.status == 'SUCCESS':
            response_data['errors'] = result.result.get('errors', [])
        elif result.status == 'FAILURE':
            response_data['error_message'] = str(result.result)
        elif result.status == 'PENDING':
            response_data['message'] = 'The task is still being processed.'
        else:
            response_data['message'] = 'The task has already been processed please wait.'

        return Response(response_data)
