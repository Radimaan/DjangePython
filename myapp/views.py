from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User  # ✅ isticmaal model-ka saxda ah

# ----------- LOGIN VIEW -----------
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


# ----------- REGISTER VIEW -----------
@login_required(login_url='login')
def register_view(request):
    alert_message = None
    alert_type = None
    show = User.objects.all()

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            alert_message = "Passwords do not match!"
            alert_type = "error"
        elif User.objects.filter(email=email).exists():
            alert_message = "Email already exists!"
            alert_type = "error"
        elif User.objects.filter(username=username).exists():
            alert_message = "Username already taken!"
            alert_type = "error"
        else:
            # ✅ Save user using Django's built-in method
            User.objects.create_user(username=username, email=email, password=password)
            alert_message = "Registration successful!"
            alert_type = "success"

    return render(request, "myapp/index.html", {
        "alert_message": alert_message,
        "alert_type": alert_type,
        "show": show
    })


# ----------- DASHBOARD VIEW -----------
@login_required(login_url='login')
def dashboard_view(request):
    return render(request, "myapp/dashboard.html")
