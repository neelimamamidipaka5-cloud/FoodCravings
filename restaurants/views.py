
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.db import transaction

from .forms import OwnerSignUpForm, RestaurantRegistrationForm


def owner_signup(request):

    if request.method == "POST":
        owner_form = OwnerSignUpForm(request.POST)
        restaurant_form = RestaurantRegistrationForm(request.POST)

        if owner_form.is_valid() and restaurant_form.is_valid():

            with transaction.atomic():
                owner = owner_form.save()

                restaurant = restaurant_form.save(commit=False)
                restaurant.owner = owner
                restaurant.save()

            login(request, owner)
            return redirect("home")

    else:
        owner_form = OwnerSignUpForm()
        restaurant_form = RestaurantRegistrationForm()

    return render(
        request,
        "restaurants/register.html",
        {
            "owner_form": owner_form,
            "restaurant_form": restaurant_form,
        }
    )
