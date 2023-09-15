import json
from django.http import HttpResponse
from django.core.serializers.json import DjangoJSONEncoder

def get_data_muestras(request):

    from ext.modules.muestras.models import Muestra
    from django.db.models import Q

    result = {'status': True}

    try:
        opportunity_id = request.POST.get('opportunity_id', False)
        q_filters = Q()
        q_filters &= Q(opportunity_id=opportunity_id)
        q_filters &= ~Q(cstm_estado_muestra__in=['Ganada FV', 'Aprobada Proyecto', 'Perdida'])
        muestras = Muestra.objects.filter(q_filters)
        
        if muestras:
            result['status'] = False
        
    except Exception as error:
        print("get_data_muestras =>", error)
        pass
    
    return HttpResponse(json.dumps(result,cls=DjangoJSONEncoder), content_type='application/json')

def send_muestra_to_unoee(request):
    result = {}
    try:
        if 'multipart/form-data' not in str(request.META.get('CONTENT_TYPE', '')):
            request.POST = json.loads(request.body.decode('utf-8'))
        from ext.modules.muestras.integration.MuestrasToUnoEE import MuestrasToUnoEE
        muestra_id = request.POST.get('muestra_id', False)
        test = request.POST.get('test', False)
        muestrasToUnoEE = MuestrasToUnoEE(muestra_id, test=test)
        result = muestrasToUnoEE.process()
    except Exception as error:
        # quote_id = request.POST.get('quote_id', False)
        # if quote_id:
        #     from product.sales.modules.quotes.models import Quote
        #     Quote.objects.filter(id=quote_id, sent_to_unoee=False).update(unoee_document="")
        result = {'status': False, 'errors': [{'error':'se ha presentando un error al tratar de enviar el pedido: ' + str(error)}] , 'source_error': 'crm'}
    return HttpResponse(json.dumps(result, cls=DjangoJSONEncoder))


def consultar_mvtos_muestra(request):

    from ext.modules.muestras.models import Muestra, MuestraMvto

    result = []
    try:
        id_muestra = request.POST.get('id_muestra', False)
        muestra = Muestra.objects.get(id=id_muestra)
        movimientos = MuestraMvto.objects.filter(muestra=muestra)
        for mvto in movimientos:
            try:
                element = {
                    'id': mvto.id,
                    'ref': mvto.item.referencia,
                    'descripcion': mvto.descripcion,
                    'id_item': mvto.id_item,
                    'item_id': mvto.item_id,
                    'id_um_inventario': mvto.unidad_medida,
                    'cantidad': float(mvto.cantidad),
                    'observaciones': mvto.description,
                    'precio': mvto.valor_unitario,
                    'subtotal': mvto.subtotal,
                    'rowid_item_extension': mvto.rowid_item_extension,
                    'enviar': mvto.enviar_mvto,
                    'id_ext1_detalle': mvto.id_ext1_detalle,
                    'ext1_detalle_descripcion': mvto.item.ext1_detalle_descripcion,
                }
                result.append(element)
            except Exception as e:
                print("Error obteniendo mvto", e)
    except Exception as e:
        print('consultar_mvtos_muestra', e)
        pass
    return HttpResponse(json.dumps(result, cls=DjangoJSONEncoder))


def get_puntos_envio_list(request):

    from product.crm.modules.accounts.models import Account
    from product.sales.opal.siesa.queries.varios import getPuntosEnvio as gPE

    result = []
    res = []

    try:
        account_id = request.POST.get('account_id', False)
        account = Account.objects.get(id=account_id)     

        if account:
            res = gPE(account)

            for row in res:
                docto_list = [row.get('key'), row.get('direccion') + ' - ' + row.get('ciudad')]
                result.append(docto_list)
        
    except Exception as error:
        pass
    
    return HttpResponse(json.dumps(result,cls=DjangoJSONEncoder), content_type='application/json')


def get_data_opportunity(request):

    from product.crm.modules.opportunities.models import Opportunity

    result = {'sales_stage': ''}

    try:
        opportunity_id = request.POST.get('opportunity_id', False)
        opportunity = Opportunity.objects.get(id=opportunity_id)     

        if opportunity:
            result['sales_stage'] = opportunity.sales_stage
        
    except Exception as error:
        pass
    
    return HttpResponse(json.dumps(result,cls=DjangoJSONEncoder), content_type='application/json')


def consultar_items_muestra(request):
    from product.items_opal.modules.items_opal.models import Item
    from ext.modules.muestras.muestras_functions import get_items_muestras
    from django.db.models import Q

    items_list = []
    try:
        id_item_busqueda = request.POST.get('id_item_busqueda', None)
        referencia_busqueda = request.POST.get('referencia_busqueda', None)
        ref_busqueda = request.POST.get('ref_busqueda', None)
        # tipo_items = request.POST.get('tipo_items', None)
        filters = Q()

        if id_item_busqueda:
            filters &= Q(id_item__icontains=id_item_busqueda)
        if referencia_busqueda:
            filters &= Q(referencia__icontains=referencia_busqueda)

        filters &= ~Q(rowid_item_extension=None)
        filters &= ~Q(rowid_item_extension='')

        items_list = get_items_muestras(id_item_busqueda, referencia_busqueda, ref_busqueda)

        #print(items_list)

    except Exception as e:
        print('consultaItemsNoFabEntryPoint', e)
        pass
    return HttpResponse(json.dumps(items_list, cls=DjangoJSONEncoder))
