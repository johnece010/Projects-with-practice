from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RequirementForm
from .models import Requirement
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'requirements/home.html')


@login_required
def submit_requirement(request):
    if request.method == 'POST':
        form = RequirementForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            return redirect('dashboard')
    else:
        form = RequirementForm()

    return render(request, 'requirements/submit.html', {'form': form})


@login_required
def dashboard(request):
    reqs = Requirement.objects.filter(user=request.user)
    return render(request, 'requirements/dashboard.html', {'reqs': reqs})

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


# 🚪 Logout
def logout_view(request):
    logout(request)
    return redirect("index")