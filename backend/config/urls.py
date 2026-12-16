
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Admin
    path('admin/', admin.site.urls),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Products Management
    path('products/', views.products_list, name='products'),
    path('products/add/', views.add_product, name='add_product'),
    path('products/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product'),

    # Inventory Management
    path('inventory/', views.inventory_list, name='inventory'),
    path('inventory/edit/<int:inventory_id>/', views.edit_inventory, name='edit_inventory'),
    path('inventory/delete/<int:inventory_id>/', views.delete_inventory, name='delete_inventory'),

    # Supplier Management
    path('suppliers/', views.suppliers_list, name='suppliers'),
    path('suppliers/add/', views.add_supplier, name='add_supplier'),
    path('suppliers/edit/<int:supplier_id>/', views.edit_supplier, name='edit_supplier'),
    path('suppliers/delete/<int:supplier_id>/', views.delete_supplier, name='delete_supplier'),

    # Customers
    path('customers/', views.customers_list, name='customers'),
    path('customers/add/', views.add_customer, name='add_customer'),
    path('customers/edit/<int:customer_id>/', views.edit_customer, name='edit_customer'),
    path('customers/delete/<int:customer_id>/', views.delete_customer, name='delete_customer'),

    # Sales / POS
    path('sales/', views.sales_list, name='sales'),
    path('sales/create/', views.create_sale, name='create_sale'),
    path('sales/<int:sale_id>/', views.sale_detail, name='sale_detail'),

    # Reports
    path('reports/', views.reports_dashboard, name='reports'),

    # Supplier Orders
    path('supplier-orders/', views.supplier_orders, name='supplier_orders'),
    path('supplier-orders/create/', views.create_supplier_order, name='create_supplier_order'),

    # REST API
    path('api/', include('products.api_urls')),
]
