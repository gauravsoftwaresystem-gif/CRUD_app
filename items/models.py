from decimal import Decimal

from django.core.validators import MinValueValidator, RegexValidator
from django.db import models

HEX_COLOR_VALIDATOR = RegexValidator(
    regex=r'^#[0-9A-Fa-f]{6}$',
    message='Enter a valid 6-digit hex color (e.g. #1f2937).',
)

IMAGE_PATH_OR_URL_VALIDATOR = RegexValidator(
    regex=r'^(https?://|/static/).+',
    message='Enter a valid http(s) URL or /static/... image path.',
)


class Product(models.Model):
    """E-commerce product record with inventory tracking and 3D studio finish."""

    class Category(models.TextChoices):
        AUDIO = 'audio', 'Audio'
        WORKSPACE = 'workspace', 'Workspace'
        HOME = 'home', 'Home & Living'
        ACCESSORIES = 'accessories', 'Accessories'

    class ModelStyle(models.TextChoices):
        SPEAKER = 'speaker', 'Smart Speaker'
        BOTTLE = 'bottle', 'Vessel / Tumbler'
        LAMP = 'lamp', 'Studio Lamp'
        HEADPHONES = 'headphones', 'Audio Arc'
        KEYBOARD = 'keyboard', 'Mechanical Keyboard'
        PACKAGE = 'package', 'Minimal Box'

    name = models.CharField(max_length=140)
    sku = models.CharField(max_length=40, unique=True)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.WORKSPACE,
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
    )
    stock = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    image_url = models.CharField(
        max_length=500,
        blank=True,
        validators=[IMAGE_PATH_OR_URL_VALIDATOR],
    )
    model_style = models.CharField(
        max_length=20,
        choices=ModelStyle.choices,
        default=ModelStyle.PACKAGE,
    )
    color_hex = models.CharField(
        max_length=7,
        default='#1e293b',
        validators=[HEX_COLOR_VALIDATOR],
    )
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at', '-created_at']

    def __str__(self) -> str:
        return f'{self.name} ({self.sku})'

    @property
    def stock_status(self) -> str:
        if self.stock == 0:
            return 'Out of Stock'
        if self.stock <= 5:
            return 'Low Stock'
        return 'In Stock'

    @property
    def inventory_value(self) -> Decimal:
        return self.price * self.stock

    def to_viewer_dict(self) -> dict:
        return {
            'id': self.pk,
            'name': self.name,
            'sku': self.sku,
            'model_style': self.model_style,
            'color_hex': self.color_hex,
        }
