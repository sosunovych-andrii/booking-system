from datetime import date

from django.test import TestCase
from django.contrib.auth.models import User
from booking.models import Booking, Room, RoomType



class RoomTypeModelTest(TestCase):
    def setUp(self):
        self.room_type = RoomType.objects.create(
            name="RoomType1",
            description="Description for RoomType1"
        )

    def test_room_type_creation(self):
        self.assertEqual(self.room_type.name, "RoomType1")
        self.assertEqual(self.room_type.description, "Description for RoomType1")


    def test_room_type_str(self):
        self.assertEqual(str(self.room_type), "RoomType1")



class RoomModelTest(TestCase):
    def setUp(self):
        self.room_type = RoomType.objects.create(
            name="RoomType1",
            description="Description for RoomType1"
        )
        self.room = Room.objects.create(
            room_type=self.room_type,
            name="Bali",
            description="Very hot place",
            capacity=3,
            price=2000,
            is_available=True
        )

    def test_room_creation(self):
        self.assertEqual(self.room.name, "Bali")
        self.assertEqual(self.room.description, "Very hot place")
        self.assertIsInstance(self.room.name, str)
        self.assertGreater(self.room.capacity, 0)
        self.assertIsInstance(float(self.room.price), float)

    def test_room_relationship(self):
        self.assertEqual(self.room.room_type, self.room_type)
        self.assertIn(self.room, self.room_type.rooms.all())



class BookingModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(
            username="fl1x",
            password="ytrewq123"
        )
        self.room_type = RoomType.objects.create(
            name="RoomType1",
            description="Description for RoomType1"
        )
        self.room = Room.objects.create(
            room_type=self.room_type,
            name="Bali",
            description="Very hot place",
            capacity=3,
            price=2000,
            is_available=True
        )
        self.booking = Booking.objects.create(
            room=self.room,
            user=self.user,
            start_date=date(2026, 8, 16),
            end_date=date(2026, 8, 23)
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.start_date, date(2026, 8, 16))
        self.assertEqual(self.booking.end_date, date(2026, 8, 23))

    def test_booking_user_relationship(self):
        self.assertEqual(self.booking.user, self.user)
