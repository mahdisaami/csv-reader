import csv
import logging

from celery import shared_task
from django.utils import timezone

from book.models import Book
from error.models import ImError

logger = logging.getLogger(__name__)


from error.models import ImportTask

@shared_task(bind=True)
def process_csv_file(self, file_path):
    import os
    filename = os.path.basename(file_path)
    task_record = ImportTask.objects.create(task_id=self.request.id, filename=filename)

    errors = []
    try:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for i, row in enumerate(reader):
                try:
                    book = Book(
                        title=row['title'],
                        author=row['author'],
                        isbn=row['isbn'],
                        publication_year=int(row['publication_year'])
                    )
                    book.full_clean()
                    book.save()
                except Exception as e:
                    ImError.objects.create(row_number=i + 1, error_message=str(e), filename=filename)
                    errors.append({'row': i + 1, 'error': str(e), 'filename': filename})

        task_record.status = 'SUCCESS'
        task_record.error_count = len(errors)
    except Exception as e:
        task_record.status = 'FAILURE'
    finally:
        task_record.completed_at = timezone.now()
        task_record.save()
    return {'status': task_record.status, 'errors': errors}
