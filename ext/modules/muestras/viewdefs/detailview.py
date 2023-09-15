### Modified 2020-11-27 08:31:55.305713

from django.utils.translation import ugettext as _


fields_def = [
	
	    (_('Datos Básicos'),
	        {
	        'params':  False,
	        'fields': [
	    	
	            {
	                'name': 'respuesta_pedido',
					
					'label': _(' '),
					
        			'col_dv': 'table-responsive col-xs-12 col-sm-12 col-md-12',
        			'custom_template': 'modules/quotes/response_send_quote.html',
        			'params': False,
	            },
	            {
	                'name': 'account',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'cstm_cliente_portencial',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'opportunity',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	            # {
	            #     'name': 'cstm_estado_muestra',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False,
	            # },
				# {
	            #     'name': 'razon_muestra',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False
	            # },
				{
	                'name': 'cstm_observaciones',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False
	            },
	            {
	                'name': 'cstm_estado_del_proyecto',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	            # {
	            #     'name': 'cstm_fecha_inicio',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False,
	            # },
	            # {
	            #     'name': 'cstm_fecha_de_cierre',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False,
	            # },
	            # {
	            #     'name': 'cstm_fecha_de_solicitud_muestras',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False,
	            # },
	            # {
	            #     'name': 'cstm_ciudad',
					
        		# 	'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        		# 	'custom_template': '',
        		# 	'params': False,
	            # },
	            {
	                'name': 'description',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'fecha_entrega',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'unoee_document',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'cstm_fecha_de_cierre_real',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False, 
	            },
				{
	                'name': 'punto_envio_id',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False, 
	            },
				{
	                'name': 'motivo',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'owner',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'creation_date',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'cstm_fecha_de_cierre_real',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False, 
	            },
				{
	                'name': 'last_edit_user',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
				{
	                'name': 'last_update',
					
        			'col_dv': 'col-xs-6 col-sm-6 col-md-6',
        			'custom_template': '',
        			'params': False,
	            },
	        ]}),
	    (_('Items'),
	        {
	        'params':  False,
	        'fields': [
	    	
	            {
	                'name': 'items',
					
					'label': _(' '),
					
        			'col_dv': 'table-responsive col-xs-12 col-sm-12 col-md-12',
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
custom_attr_buttons = {
    'fields': ['id', 'sent_to_unoee', 'cstm_estado_muestra'],
    'buttons': ['Cancel', 'Delete', 'Edit', {
        'params': {
            'ng-click': '$$nextSibling.sendMuestra(base_obj_values.id)',
            'ng-show': "!$$nextSibling.sending&&!base_obj_values.sent_to_unoee"
        },
        'directives': [],
        'class': ['btn-info'],
        'label': 'Enviar Muestra'
		'roles':[  
            'Envio muestras al ERP'
         ],
    }, {
        'params': {
            'ng-show': '$$nextSibling.sending',
            'ng-disabled': 'true'
        },
        'directives': [],
        'class': ['btn-warning'],
        'label': 'Enviando...'
    }]
}

