from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import SignUpForm
from .models import User
from feedback.models import Faculty


def home_redirect(request):
    if request.user.is_authenticated:
        if request.user.role == "student":
            return redirect("student_dashboard")
        else:
            return redirect("faculty_dashboard")
    return redirect("login")


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            if user.role == "student":
                return redirect("give_feedback")
            else:
                Faculty.objects.get_or_create(user=user)
                return redirect("faculty_dashboard")
        else:
            return render(request, "accounts/signup.html", {"form": form})
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})



from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.role == "student":
                return redirect("student_dashboard")
            else:
                return redirect("faculty_dashboard")
    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {"form": form})


