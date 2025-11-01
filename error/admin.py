from django.contrib import admin

from error.models import ImError, ImportTask


@admin.register(ImError)
class ErrorAdmin(admin.ModelAdmin):
    list_display = ('row_number', 'error_message','filename', 'timestamp')
    search_fields = ('error_message',)


@admin.register(ImportTask)
class ImportTaskAdmin(admin.ModelAdmin):
    list_display = ('task_id', 'filename', 'status', 'created_at', 'completed_at', 'error_count')
    search_fields = ('filename', 'task_id')
    list_filter = ('status', 'created_at')