__author__ = 'dmesa'

from django.utils.translation import ugettext as _

fields_def = {
    'fields': [
        {'name': 'name', 'label': _('Asunto')},
        {'name': 'status', 'label': _('Estado')},
        {'name': 'start_date', 'label': _('Inicia')},
        {'name': 'end_date', 'label': _('Termina')},
        {'name': 'event_type', 'label': _('Tipo')},
        {'name': 'location', 'label': _('Lugar')},
        {
			'name': 'parent_object', 
			'label': _('Relacionado con'),
		},
        ],
    'link_to': 'name',
    'optional_fields': {}
}