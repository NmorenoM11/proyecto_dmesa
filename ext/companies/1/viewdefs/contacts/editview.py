from django.utils.translation import ugettext as _

fields_def = [
    (_('Información Básica'),
     {'fields': [
         {
             'name': 'first_name',
             'col_dv': 'col-md-6 col-sm-6 col-xs-6'
         },
         {
             'name': 'hobbies',
             'col_dv': 'col-md-6 col-sm-6 col-xs-6'
         },
         {
             'name': 'last_name',
             'col_dv': 'col-md-6 col-sm-6 col-xs-6'
         },
         {
             'name': 'work_phone',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'mobile',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'cargo',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'tipo_contacto',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'mes_cumpleanhos',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'dia_cumpleanhos',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'rol_compra',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'description',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12',
             'params': {
                 'html_params': {
                     "ng-style": "{'height':'34px'}"
                 }
             }
         },
         {
             'name': 'email1',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'primary_address_country',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12',
             'params': {
                 'html_params': {
                     'g-places-autocomplete': ''
                 }
             }
         },
         {
             'name': 'primary_address_province',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12',
             'params': {
                 'html_params': {
                     'g-places-autocomplete': ''
                 }
             }
         },
         {
             'name': 'primary_address_city',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12',
             'params': {
                 'html_params': {
                     'g-places-autocomplete': '',
                     'options': '{ types: [\'(cities)\'] }'
                 }
             }
         },
         {
             'name': 'primary_address_street',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12',
             'params': {
                 'html_params': {
                     "ng-style": "{'height':'34px'}"
                 }
             }
         },
         {
             'name': 'account',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'lead',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
         {
             'name': 'owner',
             'col_dv': 'col-md-6 col-sm-6 col-xs-12'
         },
     ],
    }),
]

angular_controller = "base_edit_controller"

ang_dependencies = ['google.places']

css_dependencies = [
    'vendor/angular-google-places-autocomplete/autocomplete.min.css',
]

js_dependencies = [
    'https://maps.googleapis.com/maps/api/js?libraries=places',
    'vendor/angular-google-places-autocomplete/autocomplete.min.js'
]
