from datetime import datetime, timedelta

from product.utiles.modules.scheduler.models import CalendarEvent
from core.core_modules.userprofiles.models  import  UserProfile
import  threading

class SchedulerLogicHooks:
    
    def saveContentType(self, object, event, is_new, request):
        from django.contrib.contenttypes.models import ContentType
        from core.lib.fnmodel import get_model
        if object.parent:
            try:
                base_parent = get_model(object.parent)
                content_type = ContentType.objects.get_for_model(base_parent)
                object.content_type = content_type
            except:
                pass