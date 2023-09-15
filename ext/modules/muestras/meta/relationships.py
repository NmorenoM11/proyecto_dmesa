### Modified 2019-02-19 05:35:30.448775

from django.utils.translation import ugettext as _


rel_defs = [
	
    {
        'rel_name': 'accounts_muestras',
        'type': 'one_to_many',
        'left_field': 'account_set',
        'right_field': 'account',
        'label': _('Muestras'),
        'left_side': 'accounts',
        'right_side': 'muestras',
        'buttons': False,
        'hide': False,
    },
    
    {
        'rel_name': 'opportunities_muestras',
        'type': 'one_to_many',
        'left_field': 'opportunity_set',
        'right_field': 'opportunity',
        'label': _('Muestras'),
        'left_side': 'opportunities',
        'right_side': 'muestras',
        'buttons': False,
        'hide': False,
    },
    
    {
        'rel_name': 'items_opal_muestras_cstm_item_erp',
        'type': 'one_to_many',
        'left_field': '',
        'right_field': 'cstm_item_erp',
        'label': _('Muestras'),
        'left_side': 'items_opal',
        'right_side': 'muestras',
        'buttons': ['new'],
        'hide': False,
    },
    
    {
        'rel_name': 'leads_muestras_cstm_cliente_portencial',
        'type': 'one_to_many',
        'left_field': '',
        'right_field': 'cstm_cliente_portencial',
        'label': _('Muestras'),
        'left_side': 'leads',
        'right_side': 'muestras',
        'buttons': ['new'],
        'hide': False,
    },
    
]
