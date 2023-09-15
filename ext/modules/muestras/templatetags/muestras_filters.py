from django.core.serializers.json import DjangoJSONEncoder
from django.template.defaulttags import register
from django import template
import json

@register.filter(name='get_puntos_envio_list')
def get_puntos_envio_list(account_obj=None):
    
    from product.sales.opal.siesa.queries.varios import getPuntosEnvio as gPE
    #print("====", account_obj)
    res = []

    return json.dumps(res, cls=DjangoJSONEncoder)