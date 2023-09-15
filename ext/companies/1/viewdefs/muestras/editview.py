### Modified 2021-09-17 11:09:26.245332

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
	                'name': 'fecha_entrega',
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'punto_envio_id',
					
					'label': _('Punto Envio'),
					
        			'col_dv': 'col-xs-6 col-sm-4 col-md-4',
        			'custom_template': 'modules/muestras/punto_envio.html',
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
	                'name': 'description',
					
        			'col_dv': 'col-sm-12 col-xs-12 col-md-12',
        			'custom_template': '',
        			'params': False,
	            },
	            {
	                'name': 'pedidos_html',
					
					'label': '',
					
        			'col_dv': 'col-sm-12 col-xs-12 col-md-12',
        			'custom_template': 'modules/muestras/muestras_vista_creacion.html',
        			'params': False,
	            },
	        ]}),
]


angular_controller = 'MuestraCtrl'



poscore_js_dependencies = ['modules/muestras/muestras_controller.js']
css_dependencies = ['vendor/ui-grid/ui-grid.min.css']
js_dependencies = ['vendor/angular/angular.datatables/angular-datatables.js', 'vendor/angular/angular.datatables/angular-datatables.columnfilter.min.js', 'vendor/ui-grid/ui-grid.min.js']
ang_dependencies = ['ui.grid', 'ui.grid.pagination', 'ui.grid.autoResize']
hide_menu = False
custom_attr_buttons = []

