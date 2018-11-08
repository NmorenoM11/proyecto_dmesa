from collections import OrderedDict

events_declarations = {
    'CalendarEvent': {
        'after_save': OrderedDict(),
        'before_save': OrderedDict()
    }
}

events_declarations['CalendarEvent']['before_save']['A'] = {
    'file': 'ext.opal.logic_hooks.modules.scheduler.SchedulerLogicHookClass',
    'class': 'SchedulerLogicHooks',
    'action': 'saveContentType'
}