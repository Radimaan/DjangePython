from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Registraton   # ← adiga ayaad dhigtay modelkaaga
from django.contrib.auth import logout
from django.shortcuts import redirect


def logout_view(request):
    logout(request)  # Tani waxay tirtirtaa session-ka user-ka
    return redirect('/')  # Kadibna browser-ka dib ugu celin login page


# ----------- LOGIN VIEW (Only view that's public) -----------
def home(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('Register')
        else:
            return render(request, "myapp/login.html", {"error": "Username ama password incorrect"})

    return render(request, "myapp/login.html")


# ----------- REGISTER VIEW (Protected) -----------
@login_required(login_url='login')
def register_view(request):
    alert_message = None
    alert_type = None

    show = Registraton.objects.all()

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            alert_message = "Passwords do not match!"
            alert_type = "error"

        elif Registraton.objects.filter(email=email).exists():
            alert_message = "Email already exists!"
            alert_type = "error"

        elif Registraton.objects.filter(username=username).exists():
            alert_message = "Username already taken!"
            alert_type = "error"

        else:
            Registraton.objects.create(
                username=username,
                email=email,
                password=password
            )
            alert_message = "Registration successful!"
            alert_type = "success"

    return render(request, "myapp/index.html", {
        "alert_message": alert_message,
        "alert_type": alert_type,
        "show": show
    })


# ----------- DASHBOARD (Protected) -----------
@login_required(login_url='login')
def dashboard_view(request):
    return render(request, "myapp/dashboard.html")
