from django.contrib import admin
from .models import Product, Order


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'price',
        'stock',
        'image',
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'phone',
        'payment_method',
        'total_amount',
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'phone',
        'address',
    )

    list_filter = (
        'status',
        'payment_method',
        'created_at',
    )

    ordering = (
        '-created_at',
    )