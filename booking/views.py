from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, get_object_or_404, redirect

from booking.forms import BookingForm
from booking.models import Room, Booking


def room_list(request):
    rooms = Room.objects.filter(is_available=True)
    return render(
        request,
        "booking/room_list.html",
        {"rooms": rooms}
    )


@login_required
def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(
        request,
        "booking/room_detail.html",
        {"room": room}
    )


def create_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()

            return redirect("booking:booking_list")
    else:
        form = BookingForm()

    return render(
        request,
        "booking/booking_form.html",
        {"form": form}
    )


@login_required
def booking_list(request):
    bookings = Booking.objects.filter(user=request.user).select_related("room")
    return render(
        request,
        "booking/booking_list.html",
        {"bookings": bookings}
    )


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("booking:room_list")
    else:
        form = UserCreationForm()
    return render(
        request,
        "booking/register.html",
        {"form": form}
    )


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("booking:room_list")
    else:
        form = AuthenticationForm()
    return render(
        request,
        "booking/login.html",
        {"form": form}
    )


def user_logout(request):
    logout(request)
    return redirect("booking:room_list")
