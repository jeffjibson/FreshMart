from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'barcode', 'price', 'cost_price', 'quantity', 'expiry_date')
    search_fields = ('name', 'barcode')
    list_filter = ('expiry_date',)