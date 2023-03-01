from django.conf.urls import include, url
from settings import settings
from product.import_objects.modules.import_objects import views as views_import

urlpatterns = [
    url(r'^import/(?P<model>\w+)/$', views_import.import_object),
    url(r'^generate_template/(?P<module>\w+)/$', views_import.generate_template,
    name='generate_template'),
    # Examples:
    url(r'^webservices/', include('core.webservices.urls')),
    url(r'', include('core.core_modules.userprofiles.urls')),
    # url(r'^blog/', include('blog.urls')),
    url(r'^login/', include('core.core_modules.userprofiles.urls')),
    # url(r'^opalmail/', include('producto.opalmail.urls')),
    url(r'', include('core.base.urls')),
]
if settings.DEBUG:
    # static files (images, css, javascript, etc.)
    from django.views.static import serve

    urlpatterns += [
        url(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT})]

handler500 = 'core.base.views.handle_server_error'