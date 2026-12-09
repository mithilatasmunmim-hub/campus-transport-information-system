
from django.db import models
from django.core.exceptions import ValidationError
from django.db.models import Sum

class Route(models.Model):
    route_code = models.CharField(max_length=20, unique=True)
    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.route_code} - {self.route_name}"


class Stop(models.Model):
    stop_name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.stop_name
class RouteStop(models.Model):
    route = models.ForeignKey(
        Route,
        on_delete=models.CASCADE,
        related_name='route_stops'
    )

    stop = models.ForeignKey(
        Stop,
        on_delete=models.CASCADE,
        related_name='stop_routes'
    )

    stop_order = models.PositiveIntegerField()

    class Meta:
        ordering = ['route', 'stop_order']
        unique_together = ('route', 'stop')

    def __str__(self):
        return f"{self.route.route_code} - {self.stop.stop_name}"
class Bus(models.Model):
        bus_number = models.CharField(max_length=20, unique=True)
        capacity = models.PositiveIntegerField()

        bus_photo = models.ImageField(
            upload_to='bus_photos/',
            blank=True,
            null=True
        )

        route = models.ForeignKey(
            Route,
            on_delete=models.CASCADE,
            related_name='buses'
        )

        is_active = models.BooleanField(default=True)

        def __str__(self):
            return self.bus_number

class TripSchedule(models.Model):
            bus = models.ForeignKey(
                Bus,
                on_delete=models.CASCADE,
                related_name='schedules'
            )

            trip_date = models.DateField()
            departure_time = models.TimeField()
            arrival_time = models.TimeField()

            note = models.TextField(blank=True)

            is_active = models.BooleanField(default=True)

            def __str__(self):
                return f"{self.bus.bus_number} - {self.trip_date}"


class Booking(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Cancelled', 'Cancelled'),
    ]

    student = models.ForeignKey(
        'accounts.StudentProfile',
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    trip = models.ForeignKey(
        TripSchedule,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    seats_requested = models.PositiveIntegerField(default=1)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    booking_date = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        super().clean()

        if (
            self.seats_requested is not None
            and self.seats_requested < 1
        ):
            raise ValidationError({
                'seats_requested': 'At least one seat must be requested.'
            })

        if self.status == 'Approved' and self.trip_id:

            approved_bookings = Booking.objects.filter(
                trip=self.trip,
                status='Approved'
            )

            if self.pk:
                approved_bookings = approved_bookings.exclude(
                    pk=self.pk
                )

            total_seats = approved_bookings.aggregate(
                total=Sum('seats_requested')
            )['total'] or 0

            if total_seats + self.seats_requested > self.trip.bus.capacity:
                raise ValidationError(
                    'Not enough seats available for this bus.'
                )

    def __str__(self):
        return f"{self.student.full_name} - {self.trip.bus.bus_number}"


class Announcement(models.Model):
                title = models.CharField(max_length=200)
                message = models.TextField()

                route = models.ForeignKey(
                    Route,
                    on_delete=models.SET_NULL,
                    null=True,
                    blank=True,
                    related_name='announcements'
                )

                published_at = models.DateTimeField(auto_now_add=True)

                is_active = models.BooleanField(default=True)

                class Meta:
                    ordering = ['-published_at']

                def __str__(self):
                    return self.title
