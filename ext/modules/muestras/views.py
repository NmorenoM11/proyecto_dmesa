from core.core_modules.userprofiles.middleware import CurrentuserMiddleware
from core.core_modules.config_manager.models import ConfigManager
from django.http import HttpResponse, HttpResponseRedirect
from core.lib.fnutils import load_function
from django.shortcuts import redirect
from django.conf import settings
from datetime import datetime
from json import loads

def edit(request, record):
    from ext.modules.muestras.models import Muestra

    muestra = Muestra.objects.get(id=record)
    current_user = CurrentuserMiddleware.get_user()
    params_obj = ConfigManager.objects.filter(name='muestras_config').first()
    params = {}

    if params_obj and params_obj.params:
        params_raw = loads(params_obj.params)
        params = params_raw.copy()

    users_config = params.get('users_config') if params.get('users_config') else []
    f_error = load_function('core.base.views', 'send_error')

    if muestra.sent_to_unoee:
        return f_error(request, 'muestras', 'La muestra ya fue enviada y no puede ser editada')

    # if muestra.cstm_estado_muestra == 'Pendiente Aprobacion GC' and current_user.id not in users_config:
    #     return f_error(request, 'muestras', 'La muestra se encuentra en estado ' + muestra.cstm_estado_muestra + ' y solo puede ser editada por los Asistentes Comerciales')

    # if muestra.cstm_estado_muestra in ['Ganada FV', 'Perdida']:
    #     return f_error(request, 'muestras', 'La muestra se encuentra en estado ' + muestra.cstm_estado_muestra + ' y no puede ser editada')

    edit_core = load_function('core.base.views', 'edit')
    return edit_core(request, 'muestras', record, False)