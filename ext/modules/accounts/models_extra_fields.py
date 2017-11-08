from django.db import models
from core.lib.model_fields.select import SelectField
from core.lib.model_fields.currency import CurrencyField
from core.lib.model_fields.multiselect import MultiSelectField
from core.lib.model_fields.StreetField import StreetField
from django.utils.translation import ugettext as _

### Modified 2017-11-07 22:29:09.386051 by Daniel Mesa ###

class FieldsAccount(models.Model):
    
    
    class Meta:
        abstract = True
    
    
product_model_change = {'Account': [{'field_name': 'criterio1', 'attr_name': 'list_name', 'value': 'private_crm_clientes_criterio_plan_004_CCFACTURACION'}, {'field_name': 'criterio2', 'attr_name': 'list_name', 'value': 'private_crm_clientes_criterio_plan_003_DESCUENTOESPECIAL'}, {'field_name': 'criterio3', 'attr_name': 'list_name', 'value': 'private_crm_clientes_criterio_plan_002_ORIGENDCAPITAL'}, {'field_name': 'criterio4', 'attr_name': 'list_name', 'value': 'private_crm_clientes_criterio_plan_001_SECTOR'}]}
_search_rel_fields = {'Account': ['name', 'identification', 'business_name']}

