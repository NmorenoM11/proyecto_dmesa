class MuestraLogicHooksClass:

    def guardar_fecha_cierre(self,object,event, is_new,request):

        from datetime import datetime

        estados_muestra = ['Ganada', 'Perdida']

        if object.cstm_estado_muestra in estados_muestra:
            object.cstm_fecha_de_cierre_real = datetime.now()


    def guardar_consecutivo(self,object,event, is_new,request):
        from django.db import connection
        from settings.serversettings import DBCONFIG

        cursor = connection.cursor()
        muestra_id = object.id
        engine_db = DBCONFIG['default'].get('ENGINE','')
        company = getattr(object,'company')  if getattr(object,'company') else '1'

        if muestra_id and is_new:          
            query = """ 
                DECLARE
                    @max_consecutive INT
                
                SELECT  
                    @max_consecutive = max( isnull( consecutivo , 0 ) ) + 1
                FROM
                    crm_muestras
                WHERE
                    consecutivo is not null
                AND 
                    company = '{company}'

                update  crm_muestras 
                    set consecutivo =   @max_consecutive,
                        name        =   'MPR-'+ RIGHT('0000000' + CAST(@max_consecutive AS VARCHAR), 7)
                where   id='{id}' """.format(id=muestra_id,company=company)
            cursor.execute(query)

    def guardar_mvtos (self, object, event, is_new, request):

        from ext.modules.muestras.models import MuestraMvto
        import json

        try:
            if request:
                mvtosAgregados = request.POST.get('items_add', False)
                mvtosEliminados = request.POST.get('items_del',False)

                if mvtosAgregados:
                    mvtosAgregados = json.loads(mvtosAgregados)
                    for item in mvtosAgregados:
                        try:
                            cantidad = 0
                            if item.get('cantidad',False):
                                cantidad = item['cantidad']
                            if item.get('id', False) == 0: #--Si el registro es nuevo--
                                mvto = MuestraMvto.objects.create(
                                    muestra=object,
                                    item_id=item.get('item_id',''), 
                                    referencia=item.get('referencia',''), 
                                    id_item=item.get('id_item',''),
                                    cantidad=cantidad,
                                    subtotal= cantidad * float(item.get('precio',0)),
                                    unidad_medida=item.get('id_um_inventario',''),
                                    valor_unitario=item.get('precio',''),
                                    rowid_item_extension=item.get('rowid_item_extension',''),
                                    descripcion=item.get('descripcion',''),
                                    observaciones=item.get('observaciones',''),
                                    enviar_mvto=item.get('enviar',False),
                                )
                            else:
                                MuestraMvto.objects.filter(id=item.get('id')).update(
                                    muestra=object,
                                    item_id=item.get('item_id',''), 
                                    referencia=item.get('referencia',''), 
                                    id_item=item.get('id_item',''),
                                    cantidad=cantidad,
                                    subtotal= cantidad * float(item.get('precio',0)),
                                    unidad_medida=item.get('id_um_inventario',''),
                                    valor_unitario=item.get('precio',''),
                                    rowid_item_extension=item.get('rowid_item_extension',''),
                                    description=item.get('observaciones',''),
                                    enviar_mvto=item.get('enviar',False),
                                )
                        except Exception as e:
                            print("[guardar_mvtos] Error al agregar item: ", e)
                if mvtosEliminados: 
                    mvtosEliminados = json.loads(mvtosEliminados)
                    for item in mvtosEliminados:
                        try:
                            mvto = MuestraMvto.objects.get(id=str(item))
                        except:
                            continue
                        if mvto:
                            mvto.delete()     
        except Exception as e:
            print("Error[guardar_mvtos]: ", e)