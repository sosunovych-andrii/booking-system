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
            # booking.user = request.user
            booking.save()

            return redirect("booking:booking_list")
    else:
        form = BookingForm()

    return render(
        request,
        "booking/booking_form.html",
        {"form": form}
    )


def booking_list(request):
    # bookings = Booking.objects.filter(user=request.user)
    bookings = Booking.objects.select_related("room")
    return render(
        request,
        "booking/booking_list.html",
        {"bookings": bookings}
    )
