# print('Ingresa al entry point')
entry_points = {

    'get_data_opportunity': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'get_data_opportunity',
        'auth_required': True
    },
    'get_puntos_envio_list': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'get_puntos_envio_list',
        'auth_required': True
    },
    'consultar_items_muestra': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'consultar_items_muestra',
        'auth_required': True
    },
    'consultar_mvtos_muestra': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'consultar_mvtos_muestra',
        'auth_required': True
    },
    'send_muestra_to_unoee': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'send_muestra_to_unoee',
        'auth_required': True
    },
    'get_data_muestras': {
        'path': 'ext.modules.muestras.muestras_entry_points',
        'function': 'get_data_muestras',
        'auth_required': True
    },

    
}
