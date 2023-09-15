from collections import OrderedDict

events_declarations = {
    'Muestra': {
        'after_save': OrderedDict(),
        'before_save': OrderedDict()
    }
}

events_declarations['Muestra']['before_save']['A'] = {
    'file': 'ext.opal.logic_hooks.MuestraLogicHooksClass',
    'class': 'MuestraLogicHooksClass',
    'action': 'guardar_fecha_cierre'
}

events_declarations['Muestra']['after_save']['B'] = {
    'file': 'ext.opal.logic_hooks.MuestraLogicHooksClass',
    'class': 'MuestraLogicHooksClass',
    'action': 'guardar_consecutivo'
}

events_declarations['Muestra']['after_save']['C'] = {
    'file': 'ext.opal.logic_hooks.MuestraLogicHooksClass',
    'class': 'MuestraLogicHooksClass',
    'action': 'guardar_mvtos'
}
