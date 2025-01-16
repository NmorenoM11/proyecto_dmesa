"""
Django settings for labpy3 project.

For more information on this file, see
https://docs.djangoproject.com/en/1.7/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/1.7/ref/settings/
"""

# Plugin require pip install django-cors-headers
# Plugin require pip install djangorestframework-expiring-authtoken
# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
import os
import sys

import datetime
from distutils.sysconfig import get_python_lib
from settings.serversettings import DBCONFIG, WSCONFIG, COMPANY_LIST, MAPS_KEY, INTERNAL_PORT, SITE_URL, GENERIC_RELATION_SCHEDULER, MAILCHIMP_CONF, MODULE_BUILDER, MAX_USERS, FLAG_NEW_STORE_PROCEDURE_DEALS, MAIL_CONF, JWT_SECRET_KEY

# from settings.extra_settings import DBCONFIG

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

INSTALLED_PRODUCTS = ['utiles', 'sales', 'crm', 'items_opal', 'siesa', 'import_objects','mobile_app', 'workflow']

# Hack DJango to find apps in diferent locations
PROJECT_ROOT = os.path.dirname(__file__)
LOCALE_PATHS = (
    PROJECT_ROOT + '/ext/locale',)
for product in INSTALLED_PRODUCTS:
    sys.path.insert(0, os.path.join(PROJECT_ROOT, "product/" + product + "/modules"))  ##Path registry
sys.path.insert(0, os.path.join(PROJECT_ROOT, "product"))  ##Path registry
sys.path.insert(1, os.path.join(PROJECT_ROOT, "ext"))  # Path Registry
sys.path.insert(2, os.path.join(PROJECT_ROOT, "core/core_modules")) # Path Registry
# sys.path.insert(3, get_python_lib() + '/core') # Path Registry


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/1.7/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'y26gh4qk22r9in^&(3$!fbpkz19m122wex%3hul!(d#-$vgbre'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# ALLOWED_HOSTS = []
ALLOWED_HOSTS = '*'

# ALLOW ALL CORS
CORS_ORIGIN_ALLOW_ALL = True

# TOKEN EXPIRING TIME
EXPIRING_TOKEN_LIFESPAN = datetime.timedelta(days=3)

# Application definition
AUTH_USER_MODEL = 'userprofiles.UserProfile'

INSTALLED_APPS = (
    #Core
    'core.base', 
    'core.core_modules.acl', 
    'core.core_modules.analytics', 
    'core.core_modules.attachments', 
    'core.core_modules.audit', 
    'core.core_modules.autosave', 
    'core.core_modules.config_manager', 
    'core.core_modules.cron', 
    'core.core_modules.engine',
    'core.core_modules.error_management', 
    'core.core_modules.oreports', 
    'core.core_modules.permission_views', 
    'core.core_modules.query_manager', 
    'core.core_modules.segments', 
    'core.core_modules.teams', 
    'core.core_modules.template_manager', 
    'core.core_modules.userprofiles', 
    'core.core_modules.webpush', 
    'core.webservices', 

    #Django basics
    'corsheaders', 
    'django.contrib.auth', 
    'django.contrib.contenttypes', 
    'django.contrib.humanize', 
    'django.contrib.messages', 
    'django.contrib.sessions', 
    'django.contrib.staticfiles', 
    'django_mobile', 
    'django_safe_settings',
    'oauth2_provider',

    #CRM 
    'product.crm.modules.accounts', 
    'product.crm.modules.campaigns', 
    'product.crm.modules.cases', 
    'product.crm.modules.contacts', 
    'product.crm.modules.leads', 

    #IMPORT
    'product.import_objects.modules.import_objects', 

    #ITEMS
    'product.items_opal.modules.items_opal', 
    'product.items_opal.modules.listasprecios', 

    #SFA
    'product.mobile_app.modules.admin_mobile', 
    'product.mobile_app.modules.sync_mobile', 
    'product.mobile_app.modules.tracker_mobile', 

    #SALES
    'product.sales.modules.opportunities', 
    'product.sales.modules.quotes', 
    'product.sales.modules.saleprofiles', 

    #SIESA
    'product.siesa.modules.dbviews', 

    #UTILES
    'product.utiles.modules.home', 
    #'product.utiles.modules.msword_templates', 
    'product.utiles.modules.notifications', 
    'product.utiles.modules.opalmail', 
    'product.utiles.modules.scheduler', 
    'product.utiles.modules.scheduler_integration', 

    #WORKFLOW
    'product.workflow.modules.wf_mail_templates', 
    'product.workflow.modules.wf_notification_templates', 
    'product.workflow.modules.workflow', 
    'product.workflow.modules.workflow_log', 

    'rest_framework',
)

# New DJANGO
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            os.path.join(BASE_DIR, 'templates'),
            os.path.join(BASE_DIR, 'ext/templates')
        ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'core.lib.context_processor.global_vars',
                'django_mobile.context_processors.flavour',
            ],
        },
    },
]

for product in INSTALLED_PRODUCTS:
    TEMPLATES[0]['DIRS'].append(
        os.path.join(BASE_DIR, 'product/' + product + '/templates')
    )

TEMPLATES[0]['DIRS'] = TEMPLATES[0]['DIRS'] + [
    os.path.join(BASE_DIR, 'core/templates'),
    os.path.join(BASE_DIR, 'core/core_modules/engine/code_templates')

]

OAUTH2_PROVIDER_APPLICATION_MODEL = 'oauth2_provider.Application'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'oauth2_provider.ext.rest_framework.OAuth2Authentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_RENDERER_CLASSES': (
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    )
}

OAUTH2_PROVIDER = {
    'SCOPES': {'read': 'Read scope', 'write': 'Write scope'},
    'ACCESS_TOKEN_EXPIRE_SECONDS': 86400 * 5, #5 días
    'ROTATE_REFRESH_TOKEN': False
}

AUTHENTICATION_BACKENDS = (
    'django.contrib.auth.backends.ModelBackend',
    'oauth2_provider.backends.OAuth2Backend'
)

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'core.core_modules.userprofiles.middleware.CurrentuserMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'oauth2_provider.middleware.OAuth2TokenMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django_mobile.middleware.MobileDetectionMiddleware',
    'django_mobile.middleware.SetFlavourMiddleware',
]

ROOT_URLCONF = 'settings.urls'

WSGI_APPLICATION = 'settings.wsgi.application'

DATABASES = DBCONFIG

# Password validation
# https://docs.djangoproject.com/en/1.10/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# ****************************************************************************+

LANGUAGE_CODE = 'es-es'

TIME_ZONE = 'America/Bogota'

USE_I18N = True

USE_L10N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/1.7/howto/static-files/

STATIC_URL = '/static/'
URL_PREFIX = ''
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = URL_PREFIX + '/home/'
LOGIN_TEMPLATE = 'base/login.html'
DEFAULT_SCHEDULER_EVENT = 'meeting'
# denied for paranoid mode
# SECURITY_POLICY = 'denied'
SECURITY_POLICY = 'access'

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

SITE_ROOT = os.path.dirname(os.path.realpath(__file__))
STATIC_ROOT = os.path.join(SITE_ROOT, '../static')

STATICFILES_DIRS = [
    os.path.join(SITE_ROOT, '../ext/static_files/'),
]

for product in INSTALLED_PRODUCTS:
    STATICFILES_DIRS.append(os.path.join( SITE_ROOT, '../product/' + product + '/static_files/'))
        

STATICFILES_DIRS.append(os.path.join(SITE_ROOT, '../core', 'static_files'))

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

UPLOADS_URL = MEDIA_URL + 'uploads/'
UPLOADS_ROOT = os.path.join(MEDIA_ROOT, 'uploads')

DEFAULT_ANGULAR_CONTROLLERS = {
    'editview': 'base_edit_controller',
    'createview': 'base_edit_controller',
    # 'inline_create': 'inline_create', implicit in detail
    'detailview': 'base_detail_controller',
    'listview': 'base_listview_controller',
}
# APPEND_SLASH=False

TEMPLATE_LOADERS = ['django_mobile.loader.Loader']

DELETE_ATTACHMENT = True

try:
    from ext.base.installed_apps import installed_apps
    for ext_app in installed_apps:
        ext_app_name = 'ext.modules.{}'.format(ext_app)
        if not ext_app_name in INSTALLED_APPS:
            INSTALLED_APPS = INSTALLED_APPS + (ext_app_name, )
except:
    pass

MIGRATION_MODULES = {}
for app in INSTALLED_APPS:
    app_name = app.split('.')[-1:][0]
    MIGRATION_MODULES[app_name] = 'ext.migrations.' + app_name

#python manage.py django_safe_settings_encrypt PASSWORD
#Si la contraseña tiene $ se debe poner un \ antes del $ al generar la contraseña
#Ejemplo: 
#Password: Ejmplo$12$%
#python manage.py django_safe_settings_encrypt Ejmplo\$12\$%
from django_safe_settings.patch import patch_all
patch_all()

# ACTIVACION DE LOGGER
# - Para activar el logger se debe  modificar el archivo settings.py y 
# cambiar el valor de la variable ACTIVE_LOGGER a True o crear la 
# variable de entorno ACTIVE_LOGGER

ACTIVE_LOGGER = os.environ.get('ACTIVE_LOGGER', False)
try:
    if ACTIVE_LOGGER:
        LOGGER_APP = ('core.core_modules.logger',)
        INSTALLED_APPS = INSTALLED_APPS + LOGGER_APP
        from core.core_modules.logger.logger_conf import *
except:
    print("WARNING: No se pudo cargar el logger")
    pass

