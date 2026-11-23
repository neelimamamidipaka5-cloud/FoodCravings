
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import CustomerSignUpForm, CustomerLoginForm


# Customer Signup
def customer_signup(request):
    if request.method == "POST":
        form = CustomerSignUpForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = CustomerSignUpForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form}
    )


# Customer Login
def customer_login(request):
    if request.method == "POST":
        form = CustomerLoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = CustomerLoginForm(request)

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


# Customer Logout
@login_required
def customer_logout(request):
    if request.method == "POST":
        logout(request)
        return redirect("home")

    return redirect("home")
