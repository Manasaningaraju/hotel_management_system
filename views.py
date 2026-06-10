from django.shortcuts import render, redirect, get_object_or_404
from .models import Booking

# Booking form view
def booking(request):
    booked_rooms = Booking.objects.values_list('room_number', flat=True)
    available_rooms = [i for i in range(1, 1001) if i not in booked_rooms]

    if request.method == "POST":
        room_number = int(request.POST.get("room_number"))
        if room_number in booked_rooms:
            return render(request, "booking.html", {
                "error": "Room already booked. Please choose another.",
                "available_rooms": available_rooms
            })

        Booking.objects.create(
            customer_name=request.POST.get("customer_name"),
            customer_email=request.POST.get("customer_email"),
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            room_number=room_number
        )
        return redirect("success_page")  # make sure you have this route defined

    return render(request, "booking.html", {"available_rooms": available_rooms})


# Login page
def login_page(request):
    return render(request, "login.html")


# Home page
def home(request):
    return render(request, "home.html")


# Rooms listing
def rooms(request):
    booked_rooms = Booking.objects.values_list('room_number', flat=True)
    available_rooms = [i for i in range(1, 1001) if i not in booked_rooms]
    return render(request, "rooms.html", {"available_rooms": available_rooms})


# Booking list page
def booking_list(request):
    bookings = Booking.objects.all()
    return render(request, "booking_list.html", {"bookings": bookings})


# Delete booking
def delete_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.delete()
    return redirect("booking_list")
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")  # redirect to home after successful login
        else:
            return render(request, "login.html", {"error": "Invalid username or password"})

    return render(request, "login.html")

from django.shortcuts import render

def success_page(request):
    return render(request, "success.html")
def signup(request):
    return render(request, "signup.html")

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, "signup.html")

        # Create user
        user = User.objects.create_user(username=email, email=email, password=password)
        user.first_name = fullname
        user.save()

        # Redirect to login page
        return redirect("login")

    return render(request, "signup.html")
