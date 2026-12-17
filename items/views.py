from decimal import Decimal

from django.contrib import messages
from django.db.models import F, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ProductForm
from .models import Product


def product_list(request):
    """Display e-commerce product catalog, inventory stats, search, and filters."""
    query = request.GET.get('q', '').strip()
    category_filter = request.GET.get('category', '').strip()
    stock_filter = request.GET.get('stock', '').strip()

    products = Product.objects.all()
    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(sku__icontains=query)
            | Q(description__icontains=query)
        )
    if category_filter in Product.Category.values:
        products = products.filter(category=category_filter)
    if stock_filter == 'in_stock':
        products = products.filter(stock__gt=5)
    elif stock_filter == 'low_stock':
        products = products.filter(stock__gt=0, stock__lte=5)
    elif stock_filter == 'out_of_stock':
        products = products.filter(stock=0)

    all_products = Product.objects.all()
    total_count = all_products.count()
    published_count = all_products.filter(is_active=True).count()
    low_stock_count = all_products.filter(stock__lte=5).count()
    inventory_agg = all_products.aggregate(total_val=Sum(F('price') * F('stock')))
    total_inventory_value = inventory_agg['total_val'] or Decimal('0.00')

    featured = products.first()

    return render(
        request,
        'items/product_list.html',
        {
            'products': products,
            'featured_viewer': [featured.to_viewer_dict()] if featured else [],
            'featured_product': featured,
            'total_count': total_count,
            'published_count': published_count,
            'low_stock_count': low_stock_count,
            'total_inventory_value': total_inventory_value,
            'query': query,
            'category_filter': category_filter,
            'stock_filter': stock_filter,
            'category_choices': Product.Category.choices,
        },
    )


def product_create(request):
    """Create a new product in the catalog."""
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Added "{product.name}" ({product.sku}) to catalog.')
            return redirect('items:list')
    else:
        form = ProductForm()

    return render(
        request,
        'items/product_form.html',
        {
            'form': form,
            'page_title': 'Add New Product',
            'submit_label': 'Save Product',
        },
    )


def product_detail(request, pk):
    """View a single product with interactive 3D studio preview."""
    product = get_object_or_404(Product, pk=pk)
    return render(
        request,
        'items/product_detail.html',
        {
            'product': product,
            'viewer_data': [product.to_viewer_dict()],
        },
    )


def product_update(request, pk):
    """Update an existing product."""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Updated "{product.name}".')
            return redirect('items:detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        'items/product_form.html',
        {
            'form': form,
            'product': product,
            'page_title': f'Edit {product.name}',
            'submit_label': 'Update Product',
        },
    )


def product_delete(request, pk):
    """Confirm and remove a product."""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.success(request, f'Deleted "{name}" from catalog.')
        return redirect('items:list')

    return render(request, 'items/product_confirm_delete.html', {'product': product})


@require_POST
def product_toggle_active(request, pk):
    """Toggle a product between Published and Draft."""
    product = get_object_or_404(Product, pk=pk)
    product.is_active = not product.is_active
    product.save(update_fields=['is_active', 'updated_at'])
    state = 'Published' if product.is_active else 'Draft'
    messages.info(request, f'"{product.name}" marked as {state}.')
    return redirect('items:list')
