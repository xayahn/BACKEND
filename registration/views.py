from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import UserRegistration

def home(request):
    # simple home page redirecting to login
    return redirect("login")

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        # authenticate using username == email (seed_users sets username to email)
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect("user_list")
        else:
            messages.error(request, "Invalid email or password")
            return render(request, "registration/login.html", {"email": email})
    else:
        return render(request, "registration/login.html")

@login_required
def user_list_view(request):
    users = UserRegistration.objects.all().order_by("date_registered")
    return render(request, "registration/user_list.html", {"users": users})

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")