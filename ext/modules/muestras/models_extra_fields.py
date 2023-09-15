### Modified 2021-09-17 10:54:28.643345

from core.lib.model_fields.multiselect import MultiSelectField
from core.lib.model_fields.currency import CurrencyField
from core.lib.model_fields.StreetField import StreetField
from core.lib.model_fields.select import SelectField
from django.utils.translation import ugettext as _
from django.utils import timezone
from datetime import date
from django.db import models


#== Customs import ==>>

from django.contrib.contenttypes.fields import GenericRelation

#== end customs import ==>>






class FieldsMuestra(models.Model):
	
		consecutivo = models.IntegerField(verbose_name=_("Consecutivo Interno"), blank=True, default=0, null=True)
		account = models.ForeignKey("accounts.Account", related_name="muestra", verbose_name=_("Cliente"), blank=True, db_index=True, null=True)
		opportunity = models.ForeignKey("opportunities.Opportunity", related_name="muestra", verbose_name=_("Oportunidad"), blank=False, db_index=True, null=True)
		cstm_estado_muestra = SelectField(verbose_name=_("Estado Muestra"), blank=True, null=True, max_length=100, list_name="estado_muestras_list")
		cstm_item_erp = models.ForeignKey("items_opal.Item", related_name="muestras_items_opal_08bbc48f", verbose_name=_("Item Erp"), blank=True, db_index=True, null=True)
		cstm_cantidad = models.IntegerField(verbose_name=_("Cantidad"), blank=True, default=0, null=True)
		cstm_cliente_portencial = models.ForeignKey("leads.Lead", related_name="muestras_leads_daaa23dc", verbose_name=_("Cliente Portencial"), blank=True, db_index=True, null=True)
		cstm_fecha_de_solicitud_muestras = models.DateTimeField(verbose_name=_("Fecha de Solicitud Muestras"), blank=True, default=timezone.now, null=True)
		cstm_ciudad = models.CharField(verbose_name=_("Ciudad"), blank=True, null=True, max_length=100)
		cstm_fecha_inicio = models.DateField(verbose_name=_("Fecha Inicio"), blank=True, null=True)
		cstm_fecha_de_cierre = models.DateField(verbose_name=_("Fecha de Cierre Estimada"), blank=True, null=True)
		cstm_estado_del_proyecto = SelectField(verbose_name=_("Estado Oportunidad"), blank=True, null=True, max_length=100, list_name="sales_stage_list")
		cstm_lote = models.CharField(verbose_name=_("Lote"), blank=True, null=True, max_length=255)
		cstm_observaciones = models.TextField(verbose_name=_("Observaciones del Cierre"), blank=True, null=True, max_length=255)
		cstm_fecha_de_cierre_real = models.DateField(verbose_name=_("Fecha de Cierre"), blank=True, null=True)
		tipo_items = models.CharField(verbose_name=_("Tipo Items"), blank=True, null=True, max_length=50)
		sent_to_unoee = models.BooleanField(verbose_name=_("¿Enviado al ERP?"), blank=True, default=False)
		unoee_document = models.CharField(verbose_name=_("Documento ERP"), blank=True, null=True, max_length=20)
		unoee_rowid = models.CharField(verbose_name=_("RowId ERP"), blank=True, null=True, max_length=20)
		tasa_conversion = models.FloatField(verbose_name=_("Tasa de Conversión ($)"), blank=True, default=1, null=True)
		razon_muestra = SelectField(verbose_name=_("Objetivo Muestra"), blank=False, null=True, max_length=100, list_name="objetivo_muestra_list")
		fecha_entrega = models.DateField(verbose_name=_("Fecha de Entrega"), blank=True, null=True)
		punto_envio_id = models.CharField(verbose_name=_("ID Punto Envio"), blank=True, null=True, max_length=10)
		punto_envio_desc = models.CharField(verbose_name=_("Punto de Envío"), blank=True, null=True, max_length=250)
		motivo = SelectField(verbose_name=_("Motivo"), blank=True, null=True, max_length=100, list_name="muestras_motivos_list")
	
		class Meta:
			abstract = True


product_model_change = {
	
	'Muestra':[
		 {'field_name': 'muestramvto', 'attr_name': 'verbose_name', 'value': '0'},
		 {'field_name': 'description', 'attr_name': 'verbose_name', 'value': 'Comentarios de Muestras'},
		 {'field_name': 'description', 'attr_name': 'max_length', 'value': 1000},
		 {'field_name': 'name', 'attr_name': 'verbose_name', 'value': 'Número'},
		
	],
}

_search_rel_fields = {
	
	'Muestra':[
		'name',
    ],
}

__auditable_fields__ = {
	
	'Muestra':[
		'description',
		'name',
		'owner',
    ],
}

default_order_columns = {
	
}
