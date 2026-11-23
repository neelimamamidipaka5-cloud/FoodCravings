
from django.contrib import admin
from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        "restaurant_name",
        "owner_name",
        "phone_number",
        "status",
        "created_at",
    )

    list_filter = ("status", "created_at")

    search_fields = (
        "restaurant_name",
        "owner_name",
        "phone_number",
    )

    readonly_fields = ("created_at", "updated_at")
