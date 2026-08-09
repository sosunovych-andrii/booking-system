from django.contrib import admin
from .models import Booking, Room, RoomType


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "room_type", "capacity", "price")
    list_filter = ("room_type",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "room",
        # TODO: user
        "start_date",
        "end_date",
        "status"
    )
    list_filter = ("status",)
adf
