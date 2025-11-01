from django.db import models

from lib.common_model import BaseModel


class ImError(BaseModel):
    row_number = models.IntegerField(verbose_name='Row number')
    error_message = models.TextField(verbose_name='Error message')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Timestamp')
    filename = models.TextField(verbose_name='Filename')

    class Meta:
        verbose_name = 'Import Error'
        verbose_name_plural = 'Import Errors'



class ImportTask(models.Model):
    task_id = models.CharField(max_length=255, unique=True)
    filename = models.CharField(max_length=255)
    status = models.CharField(max_length=20, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    error_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.filename} - {self.status}"
