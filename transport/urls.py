
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),

    path('routes/', views.route_list, name='route_list'),

    path(
        'routes/<int:route_id>/',
        views.route_detail,
        name='route_detail'
    ),

    path('schedules/', views.schedule_list, name='schedule_list'),

    path(
        'book/<int:trip_id>/',
        views.booking_create,
        name='booking_create'
    ),

    path(
        'my-bookings/',
        views.my_bookings,
        name='my_bookings'
    ),

    path(
        'booking/<int:booking_id>/update/',
        views.booking_update,
        name='booking_update'
    ),

    path(
        'booking/<int:booking_id>/delete/',
        views.booking_delete,
        name='booking_delete'
    ),

    path(
        'announcements/',
        views.announcement_list,
        name='announcement_list'
    ),
]
