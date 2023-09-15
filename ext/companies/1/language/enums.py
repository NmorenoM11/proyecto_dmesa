### Modified 2023-03-21 13:58:20.785771



from django.utils.translation import ugettext as _
from collections import OrderedDict
global_enums = {}


global_enums['objetivo_muestra_list'] = OrderedDict([
    ('', ''),
    ('1', _('HOMOLOGACIONES')),
    ('2', _('OBSEQUIO')),
    ('3', _('MERCADEO')),
    ('4', _('DEMOSTRACIONES')),
    ('5', _('LANZAMIENTOS')),
    ('6', _('PRUEBAS LABORATORIO')),
])

global_enums['muestras_motivos_list'] = OrderedDict([
    ('01', _('SALIDA MUESTRA A CLIENTE / VENDEDORES')),
    ('02', _('SALIDAS POR OBSEQUIO')),
])
