from django.http import Http404
from django.shortcuts import render

# Create your views here.

products_list = [
    {"id": 1, "name": "Laptop", "image": "laptop.jpg", "price": 1000, "stock": 5},
    {"id": 2, "name": "Phone", "image": "Mobile.jpg", "price": 500, "stock": 5},
    {"id": 3, "name": "earbuds", "image": "earbuds.jpg", "price": 100, "stock": 10},
]


def index(request):
    return render(request, template_name='products/index.html', context={'products': products_list})


def detail(request, product_id):
    byproduct = []
    for p in products_list:
        if p["id"] == product_id:
            byproduct = p
            break
        
    if byproduct is None:
        raise Http404("Product not found")  
    
    return render(request, template_name='products/product_detail.html', context={'product': byproduct})
