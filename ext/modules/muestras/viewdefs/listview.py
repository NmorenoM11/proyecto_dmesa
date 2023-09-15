### Modified 2020-11-27 08:33:19.225134

from django.utils.translation import ugettext as _


fields_def = {

    'fields': [
    	
        {
        	'name': 'name',
        	'label': _('Nombre'),
 		},
        
        {
        	'name': 'account',
        	'label': _('Cliente'),
 		},
        
        {
        	'name': 'opportunity',
        	'label': _('Proyecto'),
 		},
        
        {
        	'name': 'unoee_document',
        	'label': _('Documento ERP'),
 		},
        
        {
        	'name': 'creation_date',
        	'label': _('Fecha de creación'),
 		},
        
    ],
    
    'link_to': 'name',
    'optional_fields': {},
    'order_by': {
        'field': 'creation_date',
        'order': 'desc',
    },
    
}
