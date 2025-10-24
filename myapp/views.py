# myapp/views.py
from django.shortcuts import render
from .models import User
from django.http import HttpResponse

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login


def home(request):
 if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # session ka bilaab
            return redirect(' myapp/dashboard.html')  # u gudub dashboard
        else:
            return render(request, "myapp/login.html", {"error": "Username ama password incorrect"})
    
 return render(request, "myapp/login.html")

    

def register_view(request):
    alert_message = None
    alert_type = None

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        # Hubi passwords
        if password != confirm:
            alert_message = "Passwords do not match!"
            alert_type = "error"
        # Hubi haddii email hore loo diiwaangeliyey
        elif User.objects.filter(email=email).exists():
            alert_message = "Email already exists!"
            alert_type = "error"
        elif User.objects.filter(username=username).exists():
            alert_message = "Username already taken!"
            alert_type = "error"
        else:
            # Save user
            User.objects.create(username=username, email=email, password=password)
            alert_message = "Registration successful!"
            alert_type = "success"
            # Haddii aad rabto, redirect to login page:
            # return redirect('login')

    return render(request, "myapp/index.html", {
        "alert_message": alert_message,
        "alert_type": alert_type
    }) 

def dashboard_view(request):
    return render(request, "myapp/dashboard.html")
