
from django.shortcuts import render
from restaurants.models import Restaurant


def home(request):
    approved_restaurants = Restaurant.objects.filter(
        status=Restaurant.Status.APPROVED
    )

    return render(
        request,
        "core/home.html",
        {
            "restaurants": approved_restaurants
        }
    )
