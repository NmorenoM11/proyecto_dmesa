from django.db import models
from core.lib.model_fields.select import SelectField
from core.lib.model_fields.currency import CurrencyField
from core.lib.model_fields.multiselect import MultiSelectField
from core.lib.model_fields.StreetField import StreetField
from django.utils.translation import ugettext as _

### Modified 2017-11-08 00:21:04.426182 by Daniel Mesa ###

class FieldsItem(models.Model):
    
    
    class Meta:
        abstract = True
    
    
product_model_change = {'Item': [{'field_name': 'criterio_1', 'attr_name': 'list_name', 'value': 'private_items_criterio_plan_20_LINEA'}, {'field_name': 'criterio_2', 'attr_name': 'list_name', 'value': 'private_items_criterio_plan_40_MARCA'}, {'field_name': 'criterio_3', 'attr_name': 'list_name', 'value': 'private_items_criterio_plan_50_ORIGEN'}, {'field_name': 'criterio_4', 'attr_name': 'list_name', 'value': 'private_items_criterio_plan_30_SUBLINEA'}, {'field_name': 'criterio_5', 'attr_name': 'list_name', 'value': 'private_items_criterio_plan_10_TIPODEITEM'}]}
_search_rel_fields = {'Item': ['id_item', 'referencia', 'descripcion_corta']}

