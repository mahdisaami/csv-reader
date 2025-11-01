from django.db import models


class BaseModel(models.Model):
    created_on = models.DateTimeField(auto_now_add=True, verbose_name='Created time')
    updated_on = models.DateTimeField(auto_now=True, verbose_name='Updated time')

    class Meta:
        abstract = True
