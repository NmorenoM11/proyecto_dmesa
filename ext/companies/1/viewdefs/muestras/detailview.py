### Modified 2021-12-01 07:03:08.928576

from django.utils.translation import ugettext as _


fields_def = [
	
	    (_('Datos Básicos'),
	        {
	        'params':  False,
	        'fields': [
	    	
	            {
	                'name': 'account',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': {'html_params': {'ng-change': 'get_puntos_envio_list()'}},
	            },
	            {
	                'name': 'cstm_cliente_portencial',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'opportunity',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': {'html_params': {'ng-change': 'get_data_opportunity()'}},
	            },
	            {
	                'name': 'tipo_items',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': {'div_params': {'ng-hide': 'true'}},
	            },
	            {
	                'name': 'punto_envio_id',
					
					'label': _('Punto Envio'),
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': 'modules/muestras/punto_envio_detail.html',
        			'params': False,
	            },
	            {
	                'name': 'fecha_entrega',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'razon_muestra',
					
        			'col_dv': 'col-sm-4 col-xs-6 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'motivo',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'cstm_estado_del_proyecto',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'owner',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'unoee_document',
					
        			'col_dv': 'col-sm-4 col-xs-6 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'description',
					
        			'col_dv': 'col-sm-12 col-xs-12 col-md-12',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'pedidos_html',
					
					'label': _('Pedidos'),
					
        			'col_dv': 'col-sm-12 col-xs-12 col-md-12',
        			'custom_template': 'modules/muestras/muestras_detail.html',
        			'params': False,
	            },
	        ]}),
]


angular_controller = 'MuestraCtrl'



poscore_js_dependencies = ['modules/muestras/muestras_controller.js']
css_dependencies = []
js_dependencies = []
ang_dependencies = {}
hide_menu = False
custom_attr_buttons = {'fields': ['id', 'sent_to_unoee', 'cstm_estado_muestra'], 'buttons': ['Cancel', 'Delete', 'Edit', {'params': {'ng-click': '$$nextSibling.sendMuestra(base_obj_values.id)', 'ng-show': '!$$nextSibling.sending&&!base_obj_values.sent_to_unoee'}, 'directives': [], 'class': ['btn-info'], 'label': 'Enviar Muestra'}, {'params': {'ng-show': '$$nextSibling.sending', 'ng-disabled': 'true'}, 'directives': [], 'class': ['btn-warning'], 'label': 'Enviando...'}]}

