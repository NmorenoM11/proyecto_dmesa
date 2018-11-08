from django.db import models
from core.lib.model_fields.select import SelectField
from django.utils.translation import ugettext as _
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class FieldsCalendarEvent(models.Model):
    
    #Related object
    content_type = models.ForeignKey(
        ContentType,
        verbose_name=_('content page'),
        null=True,
        blank=True,
    )
    parent_object = GenericForeignKey('content_type', 'parent_id')
    parent_object.verbose_name = "Relacionado con"

    class Meta:
        abstract = True