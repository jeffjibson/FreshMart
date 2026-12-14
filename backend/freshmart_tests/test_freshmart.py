from decimal import Decimal

from django.test import TestCase

from products.models import Product
from suppliers.models import Supplier, SupplierOrder, SupplierOrderItem
from customers.models import Customer
from inventory.models import Inventory
from sales.models import Sale, SaleItem


class ProductUnitTests(TestCase):

    def test_create_product(self):
        product = Product.objects.create(
            name="Rice",
            barcode="TEST001",
            price=Decimal("2000.00"),
            cost_price=Decimal("1500.00")
        )

        self.assertEqual(product.name, "Rice")
        self.assertEqual(product.quantity, 0)
        self.assertEqual(str(product), "Rice")


class SupplierUnitTests(TestCase):

    def test_create_supplier(self):
        supplier = Supplier.objects.create(
            name="ABC Suppliers",
            contact_person="John",
            phone="0788000000",
            address="Kigali"
        )

        self.assertEqual(supplier.name, "ABC Suppliers")
        self.assertEqual(str(supplier), "ABC Suppliers")


class CustomerUnitTests(TestCase):

    def test_create_customer(self):
        customer = Customer.objects.create(
            first_name="John",
            last_name="Doe",
            phone="0788111111"
        )

        self.assertEqual(customer.first_name, "John")
        self.assertEqual(customer.loyalty_points, 0)
        self.assertEqual(str(customer), "John Doe")


class InventoryUnitTests(TestCase):

    def test_create_inventory(self):
        product = Product.objects.create(
            name="Sugar",
            barcode="TEST002",
            price=Decimal("1800.00"),
            cost_price=Decimal("1300.00")
        )

        inventory = Inventory.objects.create(
            product=product,
            quantity_in_stock=50
        )

        self.assertEqual(inventory.quantity_in_stock, 50)
        self.assertEqual(inventory.product, product)


class SalesUnitTests(TestCase):

    def test_create_sale(self):
        sale = Sale.objects.create(
            total_amount=Decimal("5000.00"),
            payment_method="CASH"
        )

        self.assertEqual(sale.total_amount, Decimal("5000.00"))
        self.assertEqual(sale.payment_method, "CASH")

    def test_create_sale_item(self):
        product = Product.objects.create(
            name="Milk",
            barcode="TEST003",
            price=Decimal("2500.00"),
            cost_price=Decimal("2000.00")
        )

        sale = Sale.objects.create(
            total_amount=Decimal("5000.00"),
            payment_method="CASH"
        )

        item = SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=2,
            unit_price=Decimal("2500.00")
        )

        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.product, product)
        self.assertEqual(sale.items.count(), 1)


class FreshMartIntegrationTests(TestCase):

    def test_supplier_product_inventory_integration(self):
        supplier = Supplier.objects.create(
            name="ABC Suppliers",
            contact_person="John",
            phone="0788222222",
            address="Kigali"
        )

        product = Product.objects.create(
            name="Cooking Oil",
            barcode="TEST004",
            supplier=supplier,
            price=Decimal("5000.00"),
            cost_price=Decimal("4000.00")
        )

        inventory = Inventory.objects.create(
            product=product,
            quantity_in_stock=100
        )

        self.assertEqual(product.supplier, supplier)
        self.assertEqual(inventory.product, product)
        self.assertEqual(inventory.quantity_in_stock, 100)

    def test_supplier_order_integration(self):
        supplier = Supplier.objects.create(
            name="Fresh Suppliers",
            contact_person="Peter",
            phone="0788333333",
            address="Kigali"
        )

        product = Product.objects.create(
            name="Beans",
            barcode="TEST005",
            supplier=supplier,
            price=Decimal("3000.00"),
            cost_price=Decimal("2500.00")
        )

        order = SupplierOrder.objects.create(
            supplier=supplier,
            total_cost=Decimal("12500.00")
        )

        item = SupplierOrderItem.objects.create(
            order=order,
            product=product,
            quantity=5,
            unit_cost=Decimal("2500.00")
        )

        self.assertEqual(order.supplier, supplier)
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(item.product, product)

    def test_customer_sales_integration(self):
        customer = Customer.objects.create(
            first_name="Jane",
            last_name="Smith",
            phone="0788444444"
        )

        product = Product.objects.create(
            name="Bread",
            barcode="TEST006",
            price=Decimal("1500.00"),
            cost_price=Decimal("1000.00")
        )

        sale = Sale.objects.create(
            customer=customer,
            total_amount=Decimal("3000.00"),
            payment_method="MOBILE_MONEY"
        )

        SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=2,
            unit_price=Decimal("1500.00")
        )

        self.assertEqual(sale.customer, customer)
        self.assertEqual(sale.items.count(), 1)
        self.assertEqual(sale.items.first().quantity, 2)
