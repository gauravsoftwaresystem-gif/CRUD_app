from decimal import Decimal

from django.core.management.base import BaseCommand

from items.models import Product

SAMPLE_PRODUCTS = [
    {
        'name': 'Beosound Studio Speaker',
        'sku': 'KN-AUD-101',
        'category': Product.Category.AUDIO,
        'price': Decimal('12999.00'),
        'stock': 18,
        'is_active': True,
        'image_url': '/static/images/products/speaker.jpg',
        'model_style': Product.ModelStyle.SPEAKER,
        'color_hex': '#1f2937',
        'description': 'Anodized aluminum 360-degree wireless desktop speaker with warm acoustic tuning and USB-C audio.',
    },
    {
        'name': 'Matte Ceramic Insulated Vessel',
        'sku': 'KN-HOM-204',
        'category': Product.Category.HOME,
        'price': Decimal('1899.00'),
        'stock': 42,
        'is_active': True,
        'image_url': '/static/images/products/tumbler.jpg',
        'model_style': Product.ModelStyle.BOTTLE,
        'color_hex': '#b45309',
        'description': 'Double-wall stainless steel bottle with a soft-touch mineral ceramic finish that keeps drinks hot for 12 hours.',
    },
    {
        'name': 'Architectural Desk Lamp',
        'sku': 'KN-WRK-309',
        'category': Product.Category.WORKSPACE,
        'price': Decimal('6499.00'),
        'stock': 4,
        'is_active': True,
        'image_url': '/static/images/products/lamp.jpg',
        'model_style': Product.ModelStyle.LAMP,
        'color_hex': '#334155',
        'description': 'Precision-machined aluminum task lamp with stepless warm-to-daylight dimming and weighted base.',
    },
    {
        'name': 'Reference Over-Ear Headphones',
        'sku': 'KN-AUD-412',
        'category': Product.Category.AUDIO,
        'price': Decimal('15499.00'),
        'stock': 11,
        'is_active': True,
        'image_url': '/static/images/products/headphones.jpg',
        'model_style': Product.ModelStyle.HEADPHONES,
        'color_hex': '#0f766e',
        'description': 'Memory-foam ear cushions, 40mm planar drivers, and 45-hour battery life built for studio monitoring.',
    },
    {
        'name': 'Modular Leather Tech Kit',
        'sku': 'KN-ACC-518',
        'category': Product.Category.ACCESSORIES,
        'price': Decimal('2799.00'),
        'stock': 9,
        'is_active': True,
        'image_url': '/static/images/products/pouch.jpg',
        'model_style': Product.ModelStyle.PACKAGE,
        'color_hex': '#92400e',
        'description': 'Structured everyday organizer crafted from full-grain vegetable-tanned leather with padded cable pockets.',
    },
    {
        'name': 'Tactile 75% Mechanical Keyboard',
        'sku': 'KN-WRK-622',
        'category': Product.Category.WORKSPACE,
        'price': Decimal('8999.00'),
        'stock': 0,
        'is_active': False,
        'image_url': '/static/images/products/keyboard.jpg',
        'model_style': Product.ModelStyle.KEYBOARD,
        'color_hex': '#374151',
        'description': 'Hot-swappable wireless mechanical keyboard with CNC aluminum frame, PBT keycaps, and tri-mode connectivity.',
    },
]


class Command(BaseCommand):
    help = 'Seed realistic sample e-commerce products with INR pricing and demo photos.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Replace existing products with the fresh demo catalog.',
        )

    def handle(self, *args, **options):
        if options['reset']:
            Product.objects.all().delete()
        elif Product.objects.exists():
            self.stdout.write(self.style.WARNING('Product table already has data; use --reset to replace.'))
            return
        Product.objects.bulk_create([Product(**data) for data in SAMPLE_PRODUCTS])
        self.stdout.write(self.style.SUCCESS(f'Seeded {len(SAMPLE_PRODUCTS)} demo e-commerce products (INR).'))
