import datetime

from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.db import models
from rest_framework.exceptions import ValidationError

from lib.common_model import BaseModel


class Book(BaseModel):
    title = models.CharField(verbose_name='Book title', max_length=100)
    author = models.CharField(verbose_name='Author name', max_length=100)

    isbn = models.CharField(
        max_length=13,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^(\d{10}|\d{13})$',
                message='ISBN must be either 10 or 13 digits long.'
            )
        ]
    )

    publication_year = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1000),
            MaxValueValidator(datetime.datetime.now().year)
        ]
    )

    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'
        ordering = ['-publication_year', 'title']

    def clean(self):
        if not self.isbn.isdigit():
            raise ValidationError("ISBN must contain only digits.")
        if len(self.isbn) not in [10, 13]:
            raise ValidationError("ISBN must be 10 or 13 digits long.")
