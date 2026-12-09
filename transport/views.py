from .models import Announcement
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from accounts.models import StudentProfile
from .models import Route, TripSchedule, Booking
from .forms import BookingForm


def home(request):
    return render(request, 'transport/home.html')


def route_list(request):
    routes = Route.objects.filter(is_active=True)

    return render(
        request,
        'transport/route_list.html',
        {'routes': routes}
    )


def route_detail(request, route_id):
    route = get_object_or_404(
        Route,
        id=route_id,
        is_active=True
    )

    return render(
        request,
        'transport/route_detail.html',
        {'route': route}
    )


def schedule_list(request):
    schedules = TripSchedule.objects.filter(
        is_active=True
    ).select_related('bus', 'bus__route').order_by(
        'trip_date', 'departure_time'
    )

    return render(
        request,
        'transport/schedule_list.html',
        {'schedules': schedules}
    )


@login_required(login_url='login')
def booking_create(request, trip_id):

    trip = get_object_or_404(
        TripSchedule,
        id=trip_id,
        is_active=True,
        bus__is_active=True
    )

    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():

            existing_booking = Booking.objects.filter(
                student=student,
                trip=trip,
                status__in=['Pending', 'Approved']
            ).exists()

            if existing_booking:
                form.add_error(
                    None,
                    "You already have an active booking for this trip."
                )

            else:
                booking = form.save(commit=False)
                booking.student = student
                booking.trip = trip
                booking.save()

                return redirect('schedule_list')

    else:
        form = BookingForm()

    return render(
        request,
        'transport/booking_form.html',
        {
            'form': form,
            'trip': trip
        }
    )
@login_required(login_url='login')
def my_bookings(request):

    student = get_object_or_404(
        StudentProfile,
        user=request.user
    )

    bookings = Booking.objects.filter(
        student=student
    ).select_related(
        'trip',
        'trip__bus',
        'trip__bus__route'
    ).order_by('-booking_date')

    return render(
        request,
        'transport/my_bookings.html',
        {'bookings': bookings}
    )
@login_required(login_url='login')
def booking_update(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        student__user=request.user,
        status='Pending'
    )

    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)

        if form.is_valid():
            form.save()
            return redirect('my_bookings')

    else:
        form = BookingForm(instance=booking)

    return render(
        request,
        'transport/booking_update.html',
        {
            'form': form,
            'booking': booking
        }
    )
@login_required(login_url='login')
def booking_delete(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        student__user=request.user,
        status='Pending'
    )

    if request.method == 'POST':
        booking.delete()
        return redirect('my_bookings')

    return render(
        request,
        'transport/booking_confirm_delete.html',
        {'booking': booking}
    )
def announcement_list(request):
    announcements = Announcement.objects.filter(
        is_active=True
    )

    return render(
        request,
        'transport/announcement_list.html',
        {'announcements': announcements}
    )