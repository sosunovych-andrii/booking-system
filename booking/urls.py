from django.urls import path
from . import views


app_name = "booking"
#booking:room_detail

urlpatterns = [
    path("", views.room_list, name="room_list"),
    path("rooms/<int:pk>/", views.room_detail, name="room_detail"),
    path("booking/create/", views.create_booking, name="create_booking"),
    path("bookings/", views.booking_list, name="booking_list"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("register/", views.register, name="register")
]
