from django.contrib import admin
from .models import Profile, Site, Event, Show, Ticket

admin.site.register(Profile)
admin.site.register(Site)
admin.site.register(Event)
admin.site.register(Show)
admin.site.register(Ticket)
