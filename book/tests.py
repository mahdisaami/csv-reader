import io
import uuid
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch


class BookCSVUploadTests(APITestCase):
    def test_upload_csv_without_file(self):
        url = reverse('csv-upload')
        response = self.client.post(url, {}, format='multipart')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    @patch('book.views.process_csv_file.delay')
    def test_upload_csv_success(self, mock_task):
        mock_task.return_value.id = 'mock-task-id'

        csv_content = b"title,author,isbn,publication_year\nBook A,Author A,1234567890,2020"
        file = io.BytesIO(csv_content)
        file.name = 'books.csv'

        url = reverse('csv-upload')
        response = self.client.post(url, {'file': file}, format='multipart')

        self.assertEqual(response.status_code, status.HTTP_202_ACCEPTED)
        self.assertIn('task_id', response.data)
        self.assertEqual(response.data['task_id'], 'mock-task-id')


class BookTaskStatusTests(APITestCase):
    @patch('book.views.AsyncResult')
    def test_task_status_pending(self, mock_result):
        mock_result.return_value.status = 'PENDING'
        mock_result.return_value.result = None

        task_id = str(uuid.uuid4())
        url = reverse('task-status', args=[task_id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'Pending')
        self.assertIn('message', response.data)

    @patch('book.views.AsyncResult')
    def test_task_status_success(self, mock_result):
        mock_result.return_value.status = 'SUCCESS'
        mock_result.return_value.result = {'errors': []}

        task_id = str(uuid.uuid4())
        url = reverse('task-status', args=[task_id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'Successful')
        self.assertEqual(response.data['errors'], [])

    @patch('book.views.AsyncResult')
    def test_task_status_failure(self, mock_result):
        mock_result.return_value.status = 'FAILURE'
        mock_result.return_value.result = Exception("Something went wrong")

        task_id = str(uuid.uuid4())
        url = reverse('task-status', args=[task_id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'Failed')
        self.assertIn('error_message', response.data)
