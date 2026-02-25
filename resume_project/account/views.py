from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# 🏠 Index page
def index(request):
    return render(request, 'account/index.html')


# 📝 Register
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "account/register.html", {"error": "User already exists"})

        User.objects.create_user(username=username, password=password)
        return redirect("login")

    return render(request, "account/register.html")


# 🔐 Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "account/login.html", {"error": "Invalid credentials"})

    return render(request, "account/login.html")


# 🚀 Dashboard (protected)
@login_required
def dashboard(request):
    return render(request, "account/dashboard.html")

# ➕ Submit Requirement
@login_required
def submit_requirement(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']

        Requirement.objects.create(
            user=request.user,
            title=title,
            description=description
        )
        return redirect('dashboard')

    return render(request, 'account/submit_requirement.html')


# 🚪 Logout
def logout_view(request):
    logout(request)
    return redirect("index")
