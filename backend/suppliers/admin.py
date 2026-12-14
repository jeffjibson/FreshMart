
from django.contrib import admin
from .models import Supplier, SupplierOrder, SupplierOrderItem


class SupplierOrderItemInline(admin.TabularInline):
    model = SupplierOrderItem
    extra = 1


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_person', 'phone', 'email')
    search_fields = ('name', 'contact_person', 'phone')


@admin.register(SupplierOrder)
class SupplierOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'supplier', 'order_date', 'status', 'total_cost')
    list_filter = ('status', 'order_date')
    search_fields = ('supplier__name',)
    inlines = [SupplierOrderItemInline]


@admin.register(SupplierOrderItem)
class SupplierOrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'unit_cost')
