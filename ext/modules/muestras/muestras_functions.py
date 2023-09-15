from product.siesa.db.manager import SiesaDbManager

def get_items_muestras(id_item=None, referencia=None, ref=None, tipo_items='Items ERP'):

	where_clausula = ""

	if id_item:
		where_clausula += " AND id_item LIKE '%{id_item}%' ".format(id_item=id_item)

	if referencia:
		where_clausula += " AND descripcion LIKE '%{referencia}%' ".format(referencia=referencia)
	
	if ref:
		where_clausula += " AND referencia LIKE '%{ref}%' ".format(ref=ref)

	if tipo_items == 'Items ERP':
		where_clausula += " AND rowid_item_extension IS NOT NULL AND rowid_item_extension <> '' "
	elif tipo_items == 'Items CRM':
		where_clausula += " AND rowid_item_extension IS NULL OR rowid_item_extension = '' "

	query = """ 
		SELECT
			id,
			id_item,
			descripcion as referencia,
			referencia as ref,
			rowid_item_extension,
			descripcion,
			id_um_inventario,
			id_ext1_detalle,
			ext1_detalle_descripcion,
			descripcion_corta,
			CASE
				WHEN(	
					SELECT
						items_precios.precio
					FROM
						items_precios
					RIGHT JOIN items_listas_precios ON
						items_precios.lista_precio_id = items_listas_precios.id
						and items_listas_precios.id_lista = '021'
						and items_listas_precios.alive = 1
					WHERE
						items_precios.item_id = items.id
						AND items_precios.unidad_medida = items.id_um_inventario
						AND items_precios.alive = 1
				) IS NULL THEN 0
				ELSE (	
					SELECT
						items_precios.precio
					FROM
						items_precios
					RIGHT JOIN items_listas_precios ON
						items_precios.lista_precio_id = items_listas_precios.id
						and items_listas_precios.id_lista = '021'
						and items_listas_precios.alive = 1
					WHERE
						items_precios.item_id = items.id
						AND items_precios.unidad_medida = items.id_um_inventario
						AND items_precios.alive = 1
				) END AS precio
		FROM
			items
		WHERE
			items.alive = 1
			{where_clausula}
	""".format(where_clausula=where_clausula)

	# print(query)

	conn = SiesaDbManager(conn_name='default')
	conn.query(query)
	return conn.dict_fetch_all()
