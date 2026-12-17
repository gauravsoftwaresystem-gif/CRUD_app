from django.urls import path

from . import views

app_name = 'items'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('products/new/', views.product_create, name='create'),
    path('products/<int:pk>/', views.product_detail, name='detail'),
    path('products/<int:pk>/edit/', views.product_update, name='update'),
    path('products/<int:pk>/delete/', views.product_delete, name='delete'),
    path('products/<int:pk>/toggle-active/', views.product_toggle_active, name='toggle_active'),
]
