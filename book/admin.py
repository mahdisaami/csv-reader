from django.contrib import admin

from book.models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'author', 'publication_year', 'isbn')
    search_fields = ('title', 'author')
    list_filter = ('publication_year',)