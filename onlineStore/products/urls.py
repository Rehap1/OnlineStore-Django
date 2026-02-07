from django.urls import path

from . import views


urlpatterns = [
    path('', views.index, name='products_index'),
    path('product/<int:product_id>/', views.detail, name='product_detail'),
    path('create', views.create, name="product_create")
]
