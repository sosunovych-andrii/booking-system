from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class RoomType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self) -> str:
        return self.name


class Room(models.Model):
    room_type = models.ForeignKey(
        RoomType,
        null=True,
        on_delete=models.SET_NULL,
        related_name="rooms"
    )

    name = models.CharField(max_length=100)
    description = models.TextField()
    capacity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled")
    ]
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="bookings"
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
        default=1
    )
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(
        choices=STATUS_CHOICES,
        default="pending"
    )

    def __str__(self) -> str:
        return f"{self.room.name}: {self.start_date} to {self.end_date}"
