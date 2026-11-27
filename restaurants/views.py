
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.db import transaction

from .models import Restaurant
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


def restaurant_detail(request, pk):

    restaurant = get_object_or_404(
        Restaurant,
        pk=pk,
        status=Restaurant.Status.APPROVED
    )

    menu_items = restaurant.menu_items.filter(
        is_available=True
    )

    return render(
        request,
        "restaurants/detail.html",
        {
            "restaurant": restaurant,
            "menu_items": menu_items,
        }
    )
