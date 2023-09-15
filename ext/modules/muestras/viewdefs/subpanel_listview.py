### Modified 2020-12-02 15:20:50.773919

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
        	'name': 'cstm_estado_muestra',
        	'label': _('Estado Muestra'),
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
