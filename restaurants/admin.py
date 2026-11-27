
from django.contrib import admin
from .models import Restaurant, MenuItem


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1

    fields = (
        "food_name",
        "food_image",
        "food_image_url",
        "description",
        "category",
        "price",
        "is_available",
        "is_popular",
    )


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

    fields = (
        "owner",
        "restaurant_name",
        "restaurant_image",
        "restaurant_image_url",
        "owner_name",
        "phone_number",
        "address",
        "description",
        "status",
        "rejection_reason",
        "created_at",
        "updated_at",
    )

    readonly_fields = ("created_at", "updated_at")

    inlines = [MenuItemInline]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):

    list_display = (
        "food_name",
        "restaurant",
        "category",
        "price",
        "is_available",
        "is_popular",
    )

    list_filter = (
        "category",
        "is_available",
        "is_popular",
    )

    search_fields = (
        "food_name",
        "restaurant__restaurant_name",
    )

    fields = (
        "restaurant",
        "food_name",
        "food_image",
        "food_image_url",
        "description",
        "category",
        "price",
        "is_available",
        "is_popular",
    )
