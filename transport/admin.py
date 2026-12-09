from django.contrib import admin
from .models import (
    Route,
    Stop,
    RouteStop,
    Bus,
    TripSchedule,
    Booking,
    Announcement
)

admin.site.register(Route)
admin.site.register(Stop)
admin.site.register(RouteStop)
admin.site.register(Bus)
admin.site.register(TripSchedule)
admin.site.register(Booking)
admin.site.register(Announcement)
# Register your models here.
