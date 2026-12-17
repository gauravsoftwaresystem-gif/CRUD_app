from django import forms

from .models import Product

INPUT_CLS = (
    'bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg '
    'focus:ring-gray-900 focus:border-gray-900 block w-full p-2.5 transition'
)


class ProductForm(forms.ModelForm):
    """E-commerce product creation and editing form."""

    class Meta:
        model = Product
        fields = [
            'name',
            'sku',
            'category',
            'price',
            'stock',
            'is_active',
            'image_url',
            'model_style',
            'color_hex',
            'description',
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={'class': INPUT_CLS, 'placeholder': 'e.g. Studio Wireless Headphones'}
            ),
            'sku': forms.TextInput(
                attrs={'class': INPUT_CLS, 'placeholder': 'e.g. AT-AUD-001'}
            ),
            'category': forms.Select(attrs={'class': INPUT_CLS}),
            'price': forms.NumberInput(
                attrs={'class': INPUT_CLS, 'step': '0.01', 'min': '0', 'placeholder': '149.00'}
            ),
            'stock': forms.NumberInput(
                attrs={'class': INPUT_CLS, 'min': '0', 'placeholder': '25'}
            ),
            'is_active': forms.CheckboxInput(
                attrs={
                    'class': 'w-4 h-4 text-gray-900 bg-gray-100 border-gray-300 rounded focus:ring-gray-900'
                }
            ),
            'image_url': forms.TextInput(
                attrs={'class': INPUT_CLS, 'placeholder': '/static/images/products/speaker.png or https://...'}
            ),
            'model_style': forms.Select(attrs={'class': INPUT_CLS}),
            'color_hex': forms.TextInput(
                attrs={
                    'type': 'color',
                    'class': 'h-10 w-full cursor-pointer rounded-lg border border-gray-300 bg-white p-1',
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'class': INPUT_CLS,
                    'rows': 4,
                    'placeholder': 'Product specifications, materials, and details...',
                }
            ),
        }
