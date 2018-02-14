from product.mobile.modules.movilidad.logic.services.wsfunctions import retriveDB, syncFileM, onlineReportM, smartySync, getCompanies

registered_functions = {
    'syncFile' : syncFileM,
    'onlineReport' : onlineReportM,
    'retrivePrepopulatedDB' : retriveDB,
    'syncModel' : smartySync,
    'getCompanies' : getCompanies
}
