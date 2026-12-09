
from datetime import date, time

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from accounts.models import StudentProfile
from .models import Route, Bus, TripSchedule, Booking


class BookingTests(TestCase):

    def setUp(self):

        self.user1 = User.objects.create_user(
            username='student1',
            password='testpass12345'
        )

        self.user2 = User.objects.create_user(
            username='student2',
            password='testpass12345'
        )

        self.student1 = StudentProfile.objects.create(
            user=self.user1,
            full_name='Student One',
            student_id='TEST001',
            department='CSE',
            phone='01800000001'
        )

        self.student2 = StudentProfile.objects.create(
            user=self.user2,
            full_name='Student Two',
            student_id='TEST002',
            department='CSE',
            phone='01800000002'
        )

        self.route = Route.objects.create(
            route_code='R01',
            route_name='Mirpur to Campus',
            start_point='Mirpur',
            end_point='Campus'
        )

        self.bus = Bus.objects.create(
            bus_number='B-TEST',
            capacity=40,
            route=self.route
        )

        self.trip = TripSchedule.objects.create(
            bus=self.bus,
            trip_date=date(2026, 12, 15),
            departure_time=time(7, 30),
            arrival_time=time(8, 30)
        )

    def test_student_can_create_booking(self):

        self.client.force_login(self.user1)

        response = self.client.post(
            reverse('booking_create', args=[self.trip.id]),
            {'seats_requested': 1}
        )

        self.assertRedirects(
            response,
            reverse('schedule_list')
        )

        self.assertTrue(
            Booking.objects.filter(
                student=self.student1,
                trip=self.trip
            ).exists()
        )

    def test_duplicate_booking_is_prevented(self):

        Booking.objects.create(
            student=self.student1,
            trip=self.trip,
            seats_requested=1
        )

        self.client.force_login(self.user1)

        response = self.client.post(
            reverse('booking_create', args=[self.trip.id]),
            {'seats_requested': 1}
        )

        self.assertContains(
            response,
            'You already have an active booking for this trip.'
        )

        self.assertEqual(
            Booking.objects.filter(
                student=self.student1,
                trip=self.trip
            ).count(),
            1
        )

    def test_student_can_only_see_own_bookings(self):

        Booking.objects.create(
            student=self.student1,
            trip=self.trip,
            seats_requested=1
        )

        Booking.objects.create(
            student=self.student2,
            trip=self.trip,
            seats_requested=2
        )

        self.client.force_login(self.user1)

        response = self.client.get(
            reverse('my_bookings')
        )

        self.assertEqual(
            response.context['bookings'].count(),
            1
        )

    def test_student_cannot_update_other_student_booking(self):

        booking = Booking.objects.create(
            student=self.student2,
            trip=self.trip,
            seats_requested=1
        )

        self.client.force_login(self.user1)

        response = self.client.get(
            reverse('booking_update', args=[booking.id])
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_delete_other_student_booking(self):

        booking = Booking.objects.create(
            student=self.student2,
            trip=self.trip,
            seats_requested=1
        )

        self.client.force_login(self.user1)

        response = self.client.get(
            reverse('booking_delete', args=[booking.id])
        )

        self.assertEqual(response.status_code, 404)

    def test_bus_capacity_validation(self):

        Booking.objects.create(
            student=self.student1,
            trip=self.trip,
            seats_requested=1,
            status='Approved'
        )

        new_booking = Booking(
            student=self.student2,
            trip=self.trip,
            seats_requested=40,
            status='Approved'
        )

        with self.assertRaises(ValidationError):
            new_booking.full_clean()
