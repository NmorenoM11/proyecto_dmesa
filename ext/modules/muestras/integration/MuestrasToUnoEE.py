from product.sales.opal.siesa.integration.webservices.ParametrosUNOEE import parametros_unoee
from product.sales.opal.siesa.integration.webservices.InterfazUNOEE import InterfazUNOEE
from product.sales.opal.siesa.classes.FnErp import getLastQuoteUnoEE
from product.sales.modules.quotes.models import Quote, QuoteMvto
from ext.modules.muestras.models import  Muestra, MuestraMvto
from datetime import datetime, timedelta, date
from core.lib.fnutils import load_function
from product.sales.opal.siesa.queries.varios import getCurrencysCia
import ast
import json
try:
    from product.siesa.webservices.SetERP import SetERP
except:
    from product.sales.opal.siesa.integration.webservices.SetERP import SetERP


class MuestrasToUnoEE:
    
    data = {}
    data_ws = ""
    quote = None
    quote_id = ""
    erp = SetERP()
    quoteMvtos = []
    saleprofile = None
    data_to_format = []
    respuesta_pedido = False
    interfazERP = InterfazUNOEE()
    centro_operacion = None
    fecha_entrega_cabecera = None
    punto_envio_cabecera = None
    status_send = {}
    test = False
    doctos_anulados = []
    opal_config = {}

    def __init__(self, quote_id = False, test=False):
        try:
            from core.core_modules.config_manager.models import ConfigManager
            config  = ConfigManager.objects.get(name='opalquotes_config')
            self.opal_config  = json.loads(config.params)
        except Exception as err:
            #print('error=> ',err)
            params = {}
            pass

        self.opaloBootstrap( quote_id, test )

    def opaloBootstrap(self, quote_id = False, test=False):
        self.data_to_format = []
        self.quote_id = quote_id
        self.test = test

    # def lock_quote(self):
    #     #== SENDING MARKER ==>>
    #     from django.utils import timezone
    #     import pytz
    #     from django.conf import settings
    #     from core.core_modules.userprofiles.middleware import CurrentuserMiddleware
        
    #     current_user = CurrentuserMiddleware.get_user()
    #     current_date = datetime.now().strftime('%Y%m%d')
    #     params_update = {
    #         "unoee_document" : "sending",
    #         "last_edit_user": current_user,
    #         "last_update": datetime.now()
    #     }
    #     Quote.objects.filter(id=self.quote_id).update(**params_update)

    # def unlock_quote(self):
    #     params_update = {
    #         "unoee_document" : "",
    #     }
    #     Quote.objects.filter(id=self.quote_id).update(**params_update)

    
    def before_process(self):
        
        self.quote = Muestra.objects.get(id=self.quote_id)
        self.quoteMvtos = MuestraMvto.objects.filter(muestra=self.quote, enviar_mvto=True).order_by('creation_date')
        self.data = {'cabecera': {}, 'movimientos': [], 'movimientos_to_object': {}, 'descuentos': [], 'advertencias': []}
        self.status_send = {'status': True, 'errors': [], 'message': '', 'source_error': ''}
        
        if self.quote.owner is None or not self.quote.owner:
            self.data['advertencias'].append({'error': 'La muestra no tiene Vendedor Asignado'})
            raise ValueError('La muestra no tiene Vendedor Asignado')

        self.saleprofile = self.quote.owner.saleprofile_set.first()

        if self.quote.unoee_document == "sending":
            raise ValueError('Ya se ejecuto un proceso de envio')
        
        if self.quote.sent_to_unoee == True:
            raise ValueError('La muestra ya fue enviada')
        
        if self.saleprofile is None or not self.saleprofile:
            self.data['advertencias'].append({'error': 'El Usuario Actual no tiene un perfil de Ventas'})
            raise ValueError('El Usuario Actual no tiene un perfil de Ventas')

        if len(self.quoteMvtos) <= 0:
            self.data['advertencias'].append({'error': 'La Muestra no Tiene Items'})
        
        if self.quote.account is None and self.quote.cstm_cliente_portencial:
            self.data['advertencias'].append({'error': 'La muestra no tiene un "Cliente" asignado, se debe convertir el cliente potencial a cliente'})
            raise ValueError('La muestra no tiene un "Cliente" asignado, se debe convertir el cliente potencial a cliente')

        if not self.quote.account:
            self.data['advertencias'].append({'error': 'La muestra no tiene un "Cliente" asignado'})
            raise ValueError('La muestra no tiene un "Cliente" asignado')

        custom_function = load_function('ext.opal.Muestra.QuotesToUnoEE', 'before_process')
        if custom_function:
            custom_function(self.quote, self.saleprofile, self.data)

        self.determinar_campos_cabecera()


    def process(self):

        self.before_process()
        if len(self.data['advertencias']) > 0:
            self.status_send['status'] = False
            self.status_send['errors'] = self.data['advertencias']
            self.status_send['message'] = "La muestra se proceso con errores" 
            self.status_send['source_error'] = 'crm'
            self.set_error_management()
            return self.status_send

        ## === Monedas Compañia ===>>
        monedasCompania     = getCurrencysCia(self.quote.company)
        monedaLocal         = monedasCompania.get('moneda_local') if monedasCompania else 'COP'
        monedaConversion    = monedasCompania.get('moneda_conversion') if monedasCompania else 'COP'
        monedaSucursal      = getattr(self.quote.account, 'id_moneda') if self.quote.account else 'COP'


        tipo_dcto = 'OP'
        self.centro_operacion = '001'
        condicion_pago_data = self.quote.account.condicion_pago if self.quote.account else 'CON'
        orden_compra = 'MPR' + str(self.quote.consecutivo) + datetime.now().strftime('%Y%m%d')
        
        tasaConversionLocal = 1
        tasaConversionBase = 1
        if monedaSucursal and monedaLocal and monedaConversion:
            if monedaSucursal != monedaLocal:
                tasaConversionLocal = self.quote.tasa_conversion or 0
            if monedaSucursal != monedaConversion:
                tasaConversionBase = self.quote.tasa_conversion or 0

        self.data['cabecera'] = {
            'F_CIA': self.quote.company,
            'f430_id_co': self.centro_operacion,
            'f430_id_tipo_docto': tipo_dcto,
            'f430_id_fecha': datetime.now().strftime('%Y%m%d'),
            'f430_id_tercero_fact': self.quote.account.id_tercero if self.quote.account else None,
            'f430_id_sucursal_fact':  '001', # self.quote.account.id_sucursal if self.quote.account else None,
            'f430_id_tercero_rem': self.quote.account.id_tercero if self.quote.account else None,
            'f430_id_sucursal_rem':  '001', # self.quote.account.id_sucursal if self.quote.account else None,
            'f430_id_co_fact': self.centro_operacion,
            'f430_fecha_entrega': self.fecha_entrega_cabecera.strftime("%Y%m%d"),
            'f430_num_dias_entrega': abs((date.today() - self.fecha_entrega_cabecera).days),
            'f430_id_moneda_docto': monedaSucursal,
            'f430_id_moneda_conv': monedaConversion,
            'f430_id_moneda_local': monedaLocal,
            'f430_tasa_conv': 1,
            'f430_tasa_local': tasaConversionBase,
            'f430_id_cond_pago': condicion_pago_data,
            'f430_notas': self.quote.description if self.quote.description else '.',
            'f430_id_punto_envio': self.punto_envio_cabecera,
            'f430_id_tercero_vendedor': self.quote.owner.identification,
            'f430_num_docto_referencia': orden_compra,
            'f430_referencia': 'MPR' + str(self.quote.consecutivo),
            'f430_ind_backorder': '0',
            'f430_id_clase_docto': '506',
        }

        if self.opal_config.get('private_sales_estado_quote_send_erp'):
            self.data['cabecera']['f430_ind_estado'] = self.opal_config.get('private_sales_estado_quote_send_erp','0')

        if self.test:
            self.data['cabecera']['f430_ind_estado'] = '9'
            self.doctos_anulados = ast.literal_eval(self.quote.doctos_anulados) if self.quote.doctos_anulados else []

            referencia_test = str(self.quote.consecutivo)+'T'+str(len(self.doctos_anulados)).zfill(2)
            self.data['cabecera']['f430_referencia'] = referencia_test
            self.data['cabecera']['f430_num_docto_referencia'] = referencia_test
            

        #== manejo descuentos CRM / ERP ===>>
        if self.saleprofile.manejo_descuentos == 'descuento_crm':
            self.data['cabecera']['f419_ind_descuento'] = 1

        elif self.saleprofile.manejo_descuentos == 'descuento_erp': 
            if self.saleprofile.manejo_descuentos_erp == 'aplicar_descuentos_automaticos':
                self.data['cabecera']['f419_ind_descuento'] = 0
            
            if self.saleprofile.manejo_descuentos_erp == 'descuento_informativo':
                self.data['cabecera']['f419_ind_descuento'] = 1
            
            if self.saleprofile.manejo_descuentos_erp == 'usar_descuento_auto_manual':
                self.data['cabecera']['f419_ind_descuento'] = 2

        
        cons = 1
        envio_descuento_automatico_manual = False
        
        for quotemvto in self.quoteMvtos:
            # Determinar fecha de entrega
            fecha_entrega = self.fecha_entrega_cabecera
            
            # Determinar lista de precios
            lista_precios = '021'

            # Determinar Bodega
            bodega = 'AVAME'
            
            # Determinar ccosto
            ccosto = 'CV0201'

            # Determinar unidad de negocio
            unidad_negocio = 'GAS'

            # Determinar punto de envio
            penvio = '000'

            # Determinar centro de operacion
            centro_operacion = '001'
            
            # Determinar motivo
            motivo = self.quote.motivo
            
            #== logic measure unit MVTO ==>> 
            uMedidaMvto = quotemvto.unidad_medida if quotemvto.unidad_medida else quotemvto.item.id_um_inventario

            precioUnitario = round(quotemvto.valor_unitario, 2)
            """  list prices metadata """
            from product.items_opal.modules.listasprecios.models import ListaPrecios
            tasa_conversion  = self.quote.tasa_conversion or 1
            # idListaPrecios = getattr(quotemvto,'lista_precios') if self.saleprofile.lp_x_movimiento else getattr(self.quote,'lista_precios')
            # if idListaPrecios and False:
            #     DeflistaPrecios = ListaPrecios.objects.get(id_lista = idListaPrecios)
            #     monedaListaPrecios = getattr(DeflistaPrecios,'id_moneda')
            #     if monedaListaPrecios != monedaSucursal:
            #         precioUnitario = float(precioUnitario)  * float(tasa_conversion)

            quote_body = {
                'F_CIA': self.quote.company,
                'f431_id_co': self.centro_operacion,
                'f431_id_tipo_docto': tipo_dcto,
                'f431_consec_docto': 1,
                'f431_nro_registro': cons,
                'f431_id_item': quotemvto.item.id_item,
                'f431_referencia_item': quotemvto.item.referencia,
                'f431_id_bodega': bodega,
                'f431_id_motivo': motivo,
                'f431_id_co_movto': centro_operacion,
                'f431_id_un_movto': unidad_negocio,
                'f431_id_ccosto_movto': ccosto,
                'f431_fecha_entrega': fecha_entrega.strftime("%Y%m%d"),
                'f431_num_dias_entrega': abs((date.today() - fecha_entrega).days),
                'f431_id_lista_precio': lista_precios,
                'f431_id_unidad_medida': uMedidaMvto,
                'f431_cant_pedida_base': quotemvto.cantidad,
                'f431_precio_unitario': precioUnitario,
                'f431_ind_backorder': '5',
                'f431_id_concepto': '511',
                'f431_ind_impto_asumido': 1,
                'f431_ind_obsequio': 1,
            }
            
            # if self.saleprofile.punto_envio_x_movimiento:
            #     quote_body['f431_id_punto_envio'] = self.get_react_list_value(quotemvto.punto_envio, 'Punto envio Movimiento')

            self.data['movimientos_to_object'][ cons ] = quotemvto

            # Determinar notas por Movimiento
            quote_body['f431_notas'] = quotemvto.description if quotemvto.description else '.'

            # Determinar Extensión 1
            if quotemvto.item.id_ext1_detalle:
                quote_body['f431_id_ext1_detalle'] = quotemvto.item.id_ext1_detalle

            # Determinar Extensión 2
            if quotemvto.item.id_ext2_detalle:
                quote_body['f431_id_ext2_detalle'] = quotemvto.item.id_ext2_detalle

            self.data['movimientos'].append(quote_body)

            cons += 1
        
        self.custom_process()
        self.after_process()

        if len(self.data['advertencias']) > 0:
            self.status_send['status'] = False
            self.status_send['errors'] = self.data['advertencias']
            self.status_send['message'] = "La muestra se proceso con errores" 
            self.status_send['source_error'] = 'crm'

        else:
            self.send_quote_to_erp()
        

        self.set_error_management()
        return self.status_send
            
    def after_process(self):
        # Cabecera
        self.interfazERP.setParametros(parametros_unoee["encabezado_pedido"])
        quote_header_params = self.interfazERP.formatearArray(self.data['cabecera'])
        if not quote_header_params:
            self.data['advertencias'].append({'error': self.interfazERP.getError("<br />")})
        else:
            self.data_to_format.append(quote_header_params)

        # Movimiento
        for row in self.data['movimientos']:
            if row.get('f431_codigo_paquete'):
                self.interfazERP.setParametros(parametros_unoee["movimiento_pedido_paquete"])
                quote_body_params = self.interfazERP.formatearArray(row)
            else:
                self.interfazERP.setParametros(parametros_unoee["movimiento_pedido"])
                quote_body_params = self.interfazERP.formatearArray(row)
            

            if not quote_body_params:
                self.data['advertencias'].append({'error': self.interfazERP.getError( "<br />")})
            else:
                self.data_to_format.append(quote_body_params)
        
        # Descuento
        self.interfazERP.setParametros(parametros_unoee["descuentos_movimiento_pedido"])
        for row in self.data['descuentos']:
            quote_body_descuento_params = self.interfazERP.formatearArray(row)
            if not quote_body_descuento_params:
                self.data['advertencias'].append({'error': self.interfazERP.getError( "<br />")})
            else:
                self.data_to_format.append(quote_body_descuento_params)

        custom_function = load_function('ext.opal.Muestra.QuotesToUnoEE', 'after_process')
        if custom_function:
            custom_function(self.quote, self.saleprofile, self.data, self.data_to_format)

    def custom_process(self):
        custom_function = load_function('ext.opal.Muestra.QuotesToUnoEE', 'process_quote')
        if custom_function:
            custom_function(self.quote, self.saleprofile, self.data)

    def custom_process_after_send(self, extra_params = {}):
        try:
            custom_function = load_function('ext.opal.Muestra.QuotesToUnoEE', 'after_send') 
            if custom_function:
                custom_function(self.quote, self.saleprofile, extra_params)
        except Exception as error:
            print("Error in call function [after_send]: "+ str(error))


    def send_quote_to_erp(self):
        # raise
        self.data_ws = self.interfazERP.exportArrayToString(self.data_to_format, False, '<Linea>', '</Linea>', self.quote.company)
        custom_function = load_function('ext.opal.Muestra.QuotesToUnoEE', 'before_send')
        if custom_function:
            custom_function(self.data_ws)
        
        quoteDb = Muestra.objects.get(id=self.quote_id)
        if quoteDb.unoee_document == "sending":
            raise ValueError('Ya se ejecuto un proceso de envio')
        
        if quoteDb.sent_to_unoee == True:
            raise ValueError('La Muestra ya fue enviada')


        #=== marker ==>>>
        # self.lock_quote()

        self.respuesta_pedido = self.erp.enviar(self.data_ws, self.quote.company)
        if self.respuesta_pedido:
            # self.unlock_quote()
            self.status_send['status'] = False
            self.status_send['source_error'] = 'erp'
            for item in self.respuesta_pedido:
                if isinstance(self.respuesta_pedido, dict):
                    self.status_send['errors'].append(self.respuesta_pedido)
                    break
                if isinstance(item, tuple):
                    self.status_send['errors'].append(self.recursive_asdict(self.respuesta_pedido))
                    break
                self.status_send['errors'].append(self.recursive_asdict(item))
            
        else:
            tipo_dcto = 'OP'
            referencia_unoee = self.data['cabecera']['f430_referencia']

            document_unoee = getLastQuoteUnoEE(id_cia=self.quote.company,
                                               centro_operacion=self.centro_operacion,
                                               fecha_actual=datetime.now().strftime('%Y%m%d'),
                                               tipo_docto=tipo_dcto,
                                               rowid_tercero=self.quote.account.rowid_tercero,
                                               rowid_tercero_despacho=self.quote.account.rowid_tercero,
                                               id_sucursal= '001', # self.quote.account.id_sucursal,
                                               id_sucursal_rem= '001', # self.quote.account.id_sucursal,
                                               referencia=referencia_unoee
                                               )
            
            if document_unoee and document_unoee[0] and document_unoee[0]['consec_docto_pedido']:
                self.status_send['status'] = True
                self.status_send['errors'] = []
                self.status_send['message'] = "Pedido Enviado Con éxito " + tipo_dcto + "-" + str(document_unoee[0]['consec_docto_pedido'])
                unoee_document = tipo_dcto + "-" + str(document_unoee[0]['consec_docto_pedido'])
                
                if self.test:
                    if unoee_document not in self.doctos_anulados:
                        self.doctos_anulados.append(unoee_document)
                    self.quote.doctos_anulados = self.doctos_anulados
                else:
                    self.quote.sent_to_unoee = True
                    self.quote.unoee_document = unoee_document
                    self.quote.unoee_rowid = str(document_unoee[0]['rowid_pedido'])

                extra_params = {
                    'consec_docto_pedido': str(document_unoee[0]['consec_docto_pedido']),
                    'rowid_pedido': str(document_unoee[0]['rowid_pedido']),
                    'estado_pedido': str(document_unoee[0]['estado_pedido'])
                }
                self.custom_process_after_send(extra_params)

                self.quote.save()
            else:
                # self.unlock_quote()
                self.status_send['status'] = False
                self.status_send['errors'] = [{"error": "No se pudo consultar el consecutivo de la muestra. Revise que la conexión con el webservice sea correcta."}]
                self.status_send['source_error'] = 'crm'

    def recursive_asdict(self, d):
        """
            Convert Suds object into serializable format.
        """
        from suds.sudsobject import asdict
        from suds.sax.text import Text
        out = {}
        for k, v in asdict(d).items():
            k = k.lower()
            if hasattr(v, '__keylist__'):
                out[k] = recursive_asdict(v)
            elif isinstance(v, list):
                out[k] = []
                for item in v:
                    if hasattr(item, '__keylist__'):
                        out[k].append(recursive_asdict(item))
                    else:
                        out[k].append(
                            item.title() if isinstance(item, Text) else item)
            else:
                out[k] = str(v) if isinstance(v, Text) else v
        return out

    def determinar_campos_cabecera(self):
        # Determinar Fecha de Entrega
        self.fecha_entrega_cabecera = self.quote.fecha_entrega

        # Determinar punto de envio
        self.punto_envio_cabecera = self.quote.punto_envio_id

    def get_react_list_value(self, data_str, field = None):
        try:
            from json import loads
            dic = data_str
            try:
                dic = loads(data_str)
            except:
                pass
            
            if(isinstance(dic, dict)):
                return dic.get('key', None)
            else:
                return data_str
        except Exception as error:
            self.data['advertencias'].append({'error': str(field) +": "+ str(error)})
    

    def set_error_management(self):
        try:
            from core.core_modules.error_management.models import ErrorManagement
            #== E R R O R   M A N A G E M E N T ==>
            if len(self.status_send['errors']) > 0:
                
                logErrorObj = ErrorManagement()
                logErrorObj.producto = "ext"
                logErrorObj.module = "muestras"
                logErrorObj.record_id = self.quote_id
                logErrorObj.class_name = "Muestra"
                logErrorObj.categoria = "ext_send_muestras_to_erp"
                logErrorObj.description = json.dumps(self.status_send['errors'],default=str)
                logErrorObj.save()
        except:
            pass
