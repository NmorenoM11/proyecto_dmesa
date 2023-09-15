
from collections import OrderedDict
from ext.modules.muestras.models import Muestra

def replicateSubpanelesMuestras(lead, account):
	try:
		muestras = Muestra.objects.filter(cstm_cliente_portencial=lead)
		for muestra in muestras:
			muestra.account = account
			muestra.save()
	except Exception as e:
		pass


