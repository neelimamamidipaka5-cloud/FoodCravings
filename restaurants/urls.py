
from django.urls import path
from . import views

urlpatterns = [
    path("owner/signup/", views.owner_signup, name="owner_signup"),
    path("<int:pk>/", views.restaurant_detail, name="restaurant_detail"),
]
