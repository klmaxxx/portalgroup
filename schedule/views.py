from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from .models import Viewer, Post


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Viewer.objects.create(
                user=user, name=user.username, email=user.email if user.email else ""
            )
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
        else:
            return render(
                request,
                "accounts/login.html",
                {"form": form, "error": "Invalid username or password"},
            )
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")


@login_required
def home(request):
    return render(request, "accounts/home.html")


posts = []


@login_required
def index(request):
    error = ""

    if request.method == "POST":
        text = request.POST.get("message", "").strip()
        if text:
            Post.objects.create(user=request.user, text=text)
            return redirect("index")
        else:
            error = "Сообщение не может быть пустым."

    posts = Post.objects.all().order_by("-created_at")
    return render(request, "accounts/index.html", {"posts": posts, "error": error})
