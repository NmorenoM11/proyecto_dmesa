core_base_app.controller('MuestraCtrl', function ($scope, $http, $window, $controller, Alertify) {

    $scope.formData = {};
    $scope.response = {};
    $scope.sending = false;
    $scope.errors_erp = [];
    $scope.error_send_quote = false;

    $scope.mostrarItems = false;
    $scope.vacio_mvtos = true;

    $scope.bodega_busqueda = '';
    $scope.id_item_busqueda = '';
    $scope.referencia_busqueda = '';
    $scope.ref_busqueda = '';
    $scope.tipo_items = '';
    $scope.items = [];
    $scope.itemsErp = [];

    $scope.items_add = [];
    $scope.items_del = [];

    $scope.lista_centros_costo = [];
    $scope.lista_iniciaciones = [];
    $scope.enviar_requisicion_normal = false;

    $(document).ready(function () {
        if ($scope.detail_data) {
            $scope.obtener_mvtos($scope.detail_data.id);
        } else if ($scope.formData) {
            $scope.obtener_mvtos($scope.formData.id);
        }
        $scope.get_puntos_envio_list();
    });

    $scope.sendMuestra = function(quote_id, test=false) {

        var url = '/entry_point/send_muestra_to_unoee/';
        $scope.sending = true;
        $scope.error_send_quote = false;
        $http({
            method: 'POST',
            data: { 'muestra_id': $scope.detail_data.id, 'test':test },
            url: url,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {
            $scope.response = response;
            try {
                $scope.sending = false;
                if (response.data.status == true ) {
                    Alertify.success(response.data.message);
                    setTimeout('document.location.reload()', 500);
                } else if (typeof response.data == 'string' ) {
                    Alertify.alert(response.data);
                } else {
                    $scope.error_send_quote = true;
                    $scope.errors_erp = response.data.errors;
                    Alertify.error('Ocurrió un error durante el envío de la muestra');
                }
            } catch (error) {
                $scope.sending = false;
                Alertify.error('Ocurrió un error durante el envío de la muestra');
            }
        }, function errorCallback(response) {
            $scope.sending = false;
            Alertify.error('Ocurrió un error durante el envío de la muestra');
        });
    };

    $scope.contraerItems = function () {
        $scope.mostrarItems = !$scope.mostrarItems;
    };

    $scope.get_data_opportunity = function () {

        let opportunity_id = $scope.formData.opportunity ? $scope.formData.opportunity.id : '';
        var opportunity_data = $.param({'opportunity_id': opportunity_id});

        $http({
            method: 'POST',
            data: opportunity_data,
            url: '/entry_point/get_data_opportunity/',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {
            let response_data = response.data;

            $scope.formData.cstm_estado_del_proyecto = response_data['sales_stage'];

        }, function errorCallback(response) {
        });
    };

    $scope.get_puntos_envio_list = function () {

        let account_id = $scope.formData.account ? $scope.formData.account.id : '';
        var account_data = $.param({'account_id': account_id});

        $http({
            method: 'POST',
            data: account_data,
            url: '/entry_point/get_puntos_envio_list/',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {
            let response_data = response.data;
            $scope.itemsErp = response_data;

        }, function errorCallback(response) {
        });
    };

    $scope.get_punto_envio = function () {

        console.log($scope);
        var account_data = $.param({'account_id': $scope.detail_data.account_id});

        $http({
            method: 'POST',
            data: account_data,
            url: '/entry_point/get_puntos_envio_list/',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {
            let response_data = response.data;
            $scope.itemsErp = response_data;
            $scope.itemsErp.forEach(element => {
                if (element[0] == $scope.detail_data.punto_envio_id) {
                    $scope.detail_data.punto_envio = element[1]
                    console.log($scope.detail_data.punto_envio);
                }
            });

        }, function errorCallback(response) {
        });
    };

    $scope.obtener_mvtos = function (id) {
        var data = $.param({
            id_muestra: id,
        });

        $http({
            method: 'POST',
            url: "/entry_point/consultar_mvtos_muestra/",
            data: data,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {

            $scope.items_add = response.data;
            
            if ($scope.items_add) {
                $scope.vacio_mvtos = false;
            } else {
                $scope.vacio_mvtos = true;
            }

        }, function errorCallback(response) {
            $scope.items_add = [];
        });

    };


    $scope.filtrar = function () {
        $scope.gridOptionsRequisicion.data = [];

        // if ($scope.formData.tipo_items) {
        var data = $.param({
            id_item_busqueda: $scope.formData.id_item_busqueda,
            referencia_busqueda: $scope.formData.referencia_busqueda,
            ref_busqueda: $scope.formData.ref_busqueda,
            centro_operacion: $scope.formData.centro_operacion,
            // tipo_items: $scope.formData.tipo_items,
        });

        $http({
            method: 'POST',
            url: "/entry_point/consultar_items_muestra/",
            data: data,
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        }).then(function successCallback(response) {
            $scope.gridOptionsRequisicion.data = response.data
        }, function errorCallback(response) {
            $scope.gridOptionsRequisicion.data = [];
        });
        // } else {
        //     Alertify.error("Debe de seleccionar el tipo de items");
        // }

    };

    $scope.addItem = function (item) {

        if (item.id) {
            item['item_id'] = item.id;
        }

        item.id = 0;
        item['observaciones'] = '';
        item['cantidad'] = 0;
        item['enviar'] = false;
        $scope.items_add.push(item);
        $scope.calcularPorcentaje();
    };

    $scope.delItem = function (item) {
        $scope.items_add = $scope.items_add.filter(centro => centro != item);
        if (typeof (item) !== 'undefined' && item.id !== 0) {
            $scope.items_del.push(item.id)
        }
        $scope.calcularPorcentaje();
    };

    $scope.gridOptionsRequisicion = {
        data: $scope.items,
        enableFiltering: true,
        headerCellClass: 'text-center',
        onRegisterApi: function (gridApi) {
            $scope.gridApi = gridApi;
            $scope.gridApi.grid.registerRowsProcessor($scope.singleFilter, 200);
        },
        columnDefs: [
            {
                field: 'id_item',
                enableFiltering: true,
                displayName: 'Id Item',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 100,
                width: "10%",
            },
            {
                field: 'ref',
                enableFiltering: true,
                displayName: 'Referencia',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 150,
                width: "10%"
            },
            {
                field: 'descripcion_corta',
                enableFiltering: true,
                displayName: 'Descripción Corta',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 150,
                width: "15%",
            },
            {
                field: 'referencia',
                enableFiltering: true,
                displayName: 'Descripción',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 200,
                width: "20%",
            },
            {
                field: 'id_ext1_detalle',
                enableFiltering: true,
                displayName: 'Extensión 1',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 100,
                width: "10%"
            },
            {
                field: 'ext1_detalle_descripcion',
                enableFiltering: true,
                displayName: 'Descripción Extensión 1',
                enableColumnMenu: false,
                cellClass: 'text-center',
                minWidth: 150,
                width: "20%"
            },
            {
                field: 'id_um_inventario',
                enableFiltering: true,
                displayName: 'Unidad de Medida',
                enableColumnMenu: false,
                cellClass: 'text-center',
                width: "10%"

            },
            {
                field: 'accion',
                displayName: 'ACCIÓN',
                cellTemplate: '<div class="text-center"><button type="button" class="btn btn-primary btn-xs" ng-click="grid.appScope.addItem(row.entity)"><span class="fa fa-plus" aria-hidden="true"></span></button></div>',
                enableFiltering: false,
                enableColumnMenu: false,
                enableSorting: false,
                minWidth: 100,
                width: "10%"
            },
        ],
        paginationPageSizes: [8, 16, 32],
        paginationPageSize: 8
    };



});


