
from django.conf import settings
from django.db import models


class Restaurant(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="restaurants"
    )

    restaurant_name = models.CharField(max_length=200)

    restaurant_image = models.ImageField(
        upload_to="restaurant_images/",
        blank=True,
        null=True
    )

    restaurant_image_url = models.URLField(
        blank=True,
        null=True
    )

    owner_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()
    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    rejection_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.restaurant_name


class MenuItem(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name="menu_items"
    )

    food_name = models.CharField(max_length=200)

    food_image = models.ImageField(
        upload_to="food_images/",
        blank=True,
        null=True
    )

    food_image_url = models.URLField(
        blank=True,
        null=True
    )

    description = models.TextField(blank=True)

    category = models.CharField(
        max_length=100,
        blank=True
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    is_available = models.BooleanField(default=True)

    is_popular = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.food_name} - {self.restaurant.restaurant_name}"
