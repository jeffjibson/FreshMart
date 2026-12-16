from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_not_required
from django.views.decorators.http import require_POST
from django.views.decorators.http import require_GET
from suppliers.models import Supplier, SupplierOrder, SupplierOrderItem
from django.db import transaction
from django.core.exceptions import ValidationError
from sales.forms import SaleForm
from sales.models import Sale, SaleItem
from customers.forms import CustomerForm
from suppliers.models import Supplier
from suppliers.forms import SupplierForm
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Sum
from django.contrib import messages

from products.models import Product
from products.forms import ProductForm

from inventory.models import Inventory
from inventory.forms import InventoryForm

from customers.models import Customer
from suppliers.models import Supplier
from sales.models import Sale


# ==========================================
# DASHBOARD
# ==========================================
@require_GET
def dashboard(request):

    total_products = Product.objects.count()
    total_customers = Customer.objects.count()
    total_suppliers = Supplier.objects.count()

    today = timezone.localdate()

    today_sales = Sale.objects.filter(
        created_at__date=today
    ).aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    products = Product.objects.all().order_by('-id')[:5]

    context = {
        'total_products': total_products,
        'total_customers': total_customers,
        'total_suppliers': total_suppliers,
        'today_sales': today_sales,
        'products': products,
    }

    return render(request, 'dashboard.html', context)


# ==========================================
# PRODUCTS MANAGEMENT
# ==========================================

# View All Products
@require_GET
def products_list(request):

    products = Product.objects.all().order_by('-id')

    context = {
        'products': products,
    }

    return render(request, 'products.html', context)


# Add Product
def add_product(request):

    if request.method == 'POST':

        form = ProductForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Product added successfully!'
            )

            return redirect('products')

    else:

        form = ProductForm()

    return render(request, 'add_product.html', {
        'form': form,
    })


# Edit Product
def edit_product(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':

        form = ProductForm(request.POST, instance=product)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Product updated successfully!'
            )

            return redirect('products')

    else:

        form = ProductForm(instance=product)

    return render(request, 'edit_product.html', {
        'form': form,
        'product': product,
    })


# Delete Product
def delete_product(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':

        product.delete()

        messages.success(
            request,
            'Product deleted successfully!'
        )

        return redirect('products')

    return render(request, 'delete_product.html', {
        'product': product,
    })


# ==========================================
# INVENTORY MANAGEMENT
# ==========================================

# View Inventory
@require_GET
def inventory_list(request):

    # Create inventory records for products without one
    for product in Product.objects.all():

        Inventory.objects.get_or_create(
            product=product,
            defaults={
                'quantity_in_stock': product.quantity,
                'reorder_level': 10,
            }
        )

    inventories = Inventory.objects.select_related(
        'product'
    ).order_by('product__name')

    low_stock_count = inventories.filter(
        quantity_in_stock__lte=10
    ).count()

    context = {
        'inventories': inventories,
        'low_stock_count': low_stock_count,
    }

    return render(request, 'inventory.html', context)


# Edit Inventory
def edit_inventory(request, inventory_id):

    inventory = get_object_or_404(
        Inventory,
        id=inventory_id
    )

    if request.method == 'POST':

        form = InventoryForm(
            request.POST,
            instance=inventory
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Stock updated successfully!'
            )

            return redirect('inventory')

    else:

        form = InventoryForm(instance=inventory)

    return render(request, 'edit_inventory.html', {
        'form': form,
        'inventory': inventory,
    })


# Delete Inventory
def delete_inventory(request, inventory_id):

    inventory = get_object_or_404(
        Inventory,
        id=inventory_id
    )

    if request.method == 'POST':

        inventory.delete()

        messages.success(
            request,
            'Inventory record deleted successfully!'
        )

        return redirect('inventory')

    return render(request, 'delete_inventory.html', {
        'inventory': inventory,
    })

# ==========================================
# SUPPLIER MANAGEMENT
# ==========================================

# View All Suppliers
@require_GET
def suppliers_list(request):

    suppliers = Supplier.objects.all().order_by('-id')

    return render(request, 'suppliers.html', {
        'suppliers': suppliers,
    })


# Add Supplier
def add_supplier(request):

    if request.method == 'POST':
        form = SupplierForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier added successfully!')
            return redirect('suppliers')

    else:
        form = SupplierForm()

    return render(request, 'add_supplier.html', {
        'form': form,
    })


# Edit Supplier
def edit_supplier(request, supplier_id):

    supplier = get_object_or_404(Supplier, id=supplier_id)

    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)

        if form.is_valid():
            form.save()
            messages.success(request, 'Supplier updated successfully!')
            return redirect('suppliers')

    else:
        form = SupplierForm(instance=supplier)

    return render(request, 'edit_supplier.html', {
        'form': form,
        'supplier': supplier,
    })


# Delete Supplier
def delete_supplier(request, supplier_id):

    supplier = get_object_or_404(Supplier, id=supplier_id)

    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted successfully!')
        return redirect('suppliers')

    return render(request, 'delete_supplier.html', {
        'supplier': supplier,
    })

# CUSTOMERS
@require_GET
def customers_list(request):
    customers = Customer.objects.all().order_by('-id')

    return render(
        request,
        'customers.html',
        {'customers': customers}
    )


def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Customer added successfully!')
            return redirect('customers')

    else:
        form = CustomerForm()

    return render(request, 'add_customer.html', {'form': form})


def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            messages.success(request, 'Customer updated successfully!')
            return redirect('customers')

    else:
        form = CustomerForm(instance=customer)

    return render(
        request,
        'edit_customer.html',
        {'form': form, 'customer': customer}
    )


def delete_customer(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully!')
        return redirect('customers')

    return render(
        request,
        'delete_customer.html',
        {'customer': customer}
    )

# SALES / POS
@require_GET
def sales_list(request):
    sales = Sale.objects.select_related('customer').order_by('-id')

    return render(
        request,
        'sales.html',
        {'sales': sales}
    )


def create_sale(request):
    products = Product.objects.all().order_by('name')

    if request.method == 'POST':
        form = SaleForm(request.POST)

        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('quantity')

        if form.is_valid():
            try:
                with transaction.atomic():

                    sale = form.save(commit=False)
                    sale.total_amount = 0
                    sale.save()

                    total_amount = 0

                    if not product_ids:
                        raise ValidationError(
                            "Please select at least one product."
                        )

                    for product_id, quantity_value in zip(
                        product_ids, quantities
                    ):
                        if not product_id:
                            continue

                        quantity = int(quantity_value)

                        if quantity <= 0:
                            raise ValidationError(
                                "Quantity must be greater than zero."
                            )

                        product = Product.objects.select_for_update().get(
                            id=product_id
                        )

                        inventory = Inventory.objects.select_for_update().get(
                            product=product
                        )

                        if quantity > inventory.quantity_in_stock:
                            raise ValidationError(
                                f"Not enough stock for {product.name}. "
                                f"Available: {inventory.quantity_in_stock}"
                            )

                        unit_price = product.price
                        subtotal = unit_price * quantity

                        SaleItem.objects.create(
                            sale=sale,
                            product=product,
                            quantity=quantity,
                            unit_price=unit_price
                        )

                        total_amount += subtotal

                        inventory.quantity_in_stock -= quantity
                        inventory.save()

                        product.quantity = inventory.quantity_in_stock
                        product.save(update_fields=['quantity'])

                    sale.total_amount = total_amount
                    sale.save(update_fields=['total_amount'])

                    messages.success(
                        request,
                        'Sale completed successfully!'
                    )

                    return redirect('sales')

            except (ValidationError, ValueError, Product.DoesNotExist,
                    Inventory.DoesNotExist) as error:

                messages.error(request, str(error))

    else:
        form = SaleForm()

    return render(
        request,
        'create_sale.html',
        {
            'form': form,
            'products': products
        }
    )

@require_GET
def sale_detail(request, sale_id):
    sale = get_object_or_404(
        Sale.objects.select_related('customer').prefetch_related(
            'items__product'
        ),
        id=sale_id
    )

    return render(
        request,
        'sale_detail.html',
        {'sale': sale}
    )

# REPORTS MANAGEMENT

from django.db.models import Sum, Count
from django.utils import timezone
from sales.models import Sale, SaleItem

@require_GET
def reports_dashboard(request):
    today = timezone.localdate()

    # Today's sales
    today_sales = Sale.objects.filter(
        created_at__date=today
    )

    total_sales = today_sales.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_transactions = today_sales.count()

    total_items_sold = SaleItem.objects.filter(
        sale__created_at__date=today
    ).aggregate(
        total=Sum('quantity')
    )['total'] or 0

    # All-time sales
    all_sales = Sale.objects.all()

    overall_sales = all_sales.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    overall_transactions = all_sales.count()

    context = {
        'today': today,
        'total_sales': total_sales,
        'total_transactions': total_transactions,
        'total_items_sold': total_items_sold,
        'overall_sales': overall_sales,
        'overall_transactions': overall_transactions,
    }

    return render(request, 'reports.html', context)

# SUPPLIER ORDER MANAGEMENT
@require_GET
def supplier_orders(request):
    orders = SupplierOrder.objects.select_related(
        'supplier'
    ).order_by('-id')

    return render(
        request,
        'supplier_orders.html',
        {'orders': orders}
    )


def create_supplier_order(request):
    suppliers = Supplier.objects.all().order_by('name')
    products = Product.objects.all().order_by('name')

    if request.method == 'POST':
        supplier_id = request.POST.get('supplier')
        product_ids = request.POST.getlist('product')
        quantities = request.POST.getlist('quantity')

        try:
            with transaction.atomic():
                supplier = get_object_or_404(Supplier, id=supplier_id)

                if not product_ids:
                    raise ValidationError(
                        "Please select at least one product."
                    )

                order = SupplierOrder.objects.create(
                    supplier=supplier,
                    total_cost=0
                )

                total_cost = 0

                for product_id, quantity_value in zip(
                    product_ids, quantities
                ):
                    if not product_id:
                        continue

                    quantity = int(quantity_value)

                    if quantity <= 0:
                        raise ValidationError(
                            "Quantity must be greater than zero."
                        )

                    product = get_object_or_404(
                        Product, id=product_id
                    )

                    unit_cost = product.cost_price

                    SupplierOrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=quantity,
                        unit_cost=unit_cost
                    )

                    total_cost += unit_cost * quantity

                if not order.items.exists():
                    raise ValidationError(
                        "Please add at least one product."
                    )

                order.total_cost = total_cost
                order.save(update_fields=['total_cost'])

                messages.success(
                    request,
                    'Supplier order created successfully!'
                )

                return redirect('supplier_orders')

        except (ValidationError, ValueError, TypeError) as error:
            messages.error(request, str(error))

    return render(
        request,
        'create_supplier_order.html',
        {
            'suppliers': suppliers,
            'products': products
        }
    )

# ==========================================
# USER AUTHENTICATION
# ==========================================

@login_not_required
def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_active:

            login(request, user)

            messages.success(
                request,
                f'Welcome back, {user.username}!'
            )

            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'login.html')


@require_POST
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('login')

