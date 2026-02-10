from django.urls import path

from . import views


urlpatterns = [
    path('', views.index, name='products_index'),
    path('product/<int:product_id>/', views.detail, name='product_detail'),
    path('create', views.create, name="product_create"),
    path('delete/<int:product_id>/', views.delete, name='product_delete'),
    path('edit/<int:product_id>/', views.edit, name='product_edit')
]
