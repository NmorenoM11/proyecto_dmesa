from django.db import models
from core.lib.model_fields.multiselect import MultiSelectField

class FieldsContact(models.Model):
    hobbies = MultiSelectField(list_name='hobbies_list', verbose_name='Hobbies', null=True, blank=True)
    class Meta:
        abstract = True