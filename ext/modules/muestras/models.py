from django.db import models
from django.utils.translation import ugettext as _
from core.lib.fnmodel import get_extension_class, set_model_override
from core.lib.model_fields.currency import CurrencyField
from core.base.models import Base

extension = get_extension_class('muestras', 'Muestra', Base)

class Muestra(*extension):

    class Meta:
        db_table = 'crm_muestras'

set_model_override(Muestra, 'muestras')


extension_mvto = get_extension_class('muestras', 'MuestranMvto', Base)

class MuestraMvto(*extension_mvto): 

    muestra = models.ForeignKey('muestras.Muestra', verbose_name=_('Muestra'), null=True, blank=True)
    item = models.ForeignKey('items_opal.Item', verbose_name=_('Item'), null=True, blank=True)
    id_item = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('ID Item'))
    referencia = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Referencia'))
    descripcion = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Descripcion'))
    observaciones = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Observaciones'))
    unidad_medida = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Unidad de medida'))
    rowid_item_extension = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('rowid_item_extension'))
    cantidad = models.DecimalField(max_digits=20, decimal_places=4, default=0, blank=True, verbose_name="Cantidad")
    subtotal = CurrencyField(default=0, null=True, blank=True, verbose_name=_('Subtotal'))
    valor_unitario = models.DecimalField(max_digits=20, decimal_places=4, default=0, blank=True, verbose_name=_('Valor Unitario'))
    enviar_mvto = models.BooleanField(verbose_name=_("¿Enviar?"), blank=True, default=False)
    id_ext1_detalle = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Ext1 Detalle'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'muestras_mvto'

set_model_override(MuestraMvto, 'muestras')
