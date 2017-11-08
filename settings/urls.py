from django.conf.urls import include, url
from settings import settings

urlpatterns = [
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
