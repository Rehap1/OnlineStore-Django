from django.http import Http404
from django.shortcuts import redirect, render , get_object_or_404
from products.models import Product
from categories.models import Category




# List all products
def index(request):
    products = Product.objects.all()
    return render(request, template_name='products/index.html', context={'products': products})


# Show product details
def detail(request, product_id):
    myproduct = get_object_or_404(Product, id = product_id)
    return render(request, template_name='products/product_detail.html', context={'product': myproduct})


# Create a new product 
def create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        stock = request.POST.get('stock')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
    
        product = Product(name=name, stock=stock, price=price, description=description)
        if category_id:
            product.category_id = category_id
        if image:
            product.image = image

        product.save()
        return redirect('products_index')

    categories = Category.objects.all()
    return render(request, 'products/product_create.html', {'categories': categories})



# Delete a product
def delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        product.delete()
        return redirect('products_index')

    return render(request, 'products/product_delete.html', {'product': product})


# Edit (update) a product
def edit(request, product_id):
    editProduct = get_object_or_404(Product, id = product_id)

    if request.method == 'POST':
        editProduct.name = request.POST.get('name')
        editProduct.stock = request.POST.get('stock')
        editProduct.price = request.POST.get('price')
        category_id = request.POST.get('category')
        if category_id:
            editProduct.category_id = category_id
        image = request.FILES.get('image')
        if image:
            editProduct.image = image
        editProduct.description = request.POST.get('description')
        editProduct.save()
        return redirect('products_index')
    
    categories = Category.objects.all()
    return render(request, 'products/product_edit.html', {'product': editProduct, 'categories': categories})
