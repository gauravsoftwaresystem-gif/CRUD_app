from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Product
from .templatetags.currency import inr


class ProductModelTests(TestCase):
    def test_inr_currency_filter(self):
        self.assertEqual(inr(Decimal('12999.00')), '₹12,999.00')
        self.assertEqual(inr(Decimal('124999.50')), '₹1,24,999.50')
        self.assertEqual(inr(Decimal('499.00')), '₹499.00')
    def test_hex_color_validation(self):
        product = Product(name='Bad Color', sku='BAD-01', price=Decimal('10.00'), color_hex='invalid')
        with self.assertRaises(ValidationError):
            product.full_clean()

    def test_stock_status_and_inventory_value(self):
        p = Product(name='Lamp', sku='LMP-01', price=Decimal('50.00'), stock=3)
        self.assertEqual(p.stock_status, 'Low Stock')
        self.assertEqual(p.inventory_value, Decimal('150.00'))

        p.stock = 0
        self.assertEqual(p.stock_status, 'Out of Stock')

        p.stock = 12
        self.assertEqual(p.stock_status, 'In Stock')


class ProductCRUDTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Studio Monitor Speaker',
            sku='KN-AUD-001',
            category=Product.Category.AUDIO,
            price=Decimal('199.00'),
            stock=15,
            is_active=True,
            model_style=Product.ModelStyle.SPEAKER,
            color_hex='#1f2937',
            description='Minimalist desktop studio speaker.',
        )

    def test_list_search_and_stock_filters(self):
        resp = self.client.get(reverse('items:list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Gaurav Ecom')
        self.assertContains(resp, 'Studio Monitor Speaker')
        self.assertContains(resp, 'KN-AUD-001')

        resp_filtered = self.client.get(reverse('items:list'), {'q': 'NonExistentSKU'})
        self.assertEqual(resp_filtered.status_code, 200)
        self.assertNotContains(resp_filtered, 'Studio Monitor Speaker')

        resp_stock = self.client.get(reverse('items:list'), {'stock': 'in_stock'})
        self.assertEqual(resp_stock.status_code, 200)
        self.assertContains(resp_stock, 'Studio Monitor Speaker')

    def test_create_product(self):
        get_resp = self.client.get(reverse('items:create'))
        self.assertEqual(get_resp.status_code, 200)
        self.assertContains(get_resp, 'Add New Product')

        post_resp = self.client.post(
            reverse('items:create'),
            {
                'name': 'Matte Desk Lamp',
                'sku': 'KN-WRK-002',
                'category': Product.Category.WORKSPACE,
                'price': '129.50',
                'stock': 8,
                'is_active': True,
                'image_url': '/static/images/products/lamp.jpg',
                'model_style': Product.ModelStyle.LAMP,
                'color_hex': '#334155',
                'description': 'Adjustable LED task lamp.',
            },
            follow=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.assertTrue(Product.objects.filter(sku='KN-WRK-002').exists())

    def test_detail_view(self):
        resp = self.client.get(reverse('items:detail', args=[self.product.pk]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Studio Monitor Speaker')
        self.assertContains(resp, '₹199.00')

    def test_update_product(self):
        get_resp = self.client.get(reverse('items:update', args=[self.product.pk]))
        self.assertEqual(get_resp.status_code, 200)
        self.assertContains(get_resp, 'Update Product')

        post_resp = self.client.post(
            reverse('items:update', args=[self.product.pk]),
            {
                'name': 'Studio Monitor Speaker Pro',
                'sku': 'KN-AUD-001',
                'category': Product.Category.AUDIO,
                'price': '249.00',
                'stock': 4,
                'is_active': True,
                'image_url': '',
                'model_style': Product.ModelStyle.SPEAKER,
                'color_hex': '#0f172a',
                'description': 'Updated description.',
            },
            follow=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, 'Studio Monitor Speaker Pro')
        self.assertEqual(self.product.price, Decimal('249.00'))
        self.assertEqual(self.product.stock_status, 'Low Stock')

    def test_toggle_active(self):
        resp = self.client.post(reverse('items:toggle_active', args=[self.product.pk]), follow=True)
        self.assertEqual(resp.status_code, 200)
        self.product.refresh_from_db()
        self.assertFalse(self.product.is_active)

    def test_delete_product(self):
        get_resp = self.client.get(reverse('items:delete', args=[self.product.pk]))
        self.assertEqual(get_resp.status_code, 200)
        self.assertContains(get_resp, 'Delete Product')

        post_resp = self.client.post(reverse('items:delete', args=[self.product.pk]), follow=True)
        self.assertEqual(post_resp.status_code, 200)
        self.assertFalse(Product.objects.filter(pk=self.product.pk).exists())
