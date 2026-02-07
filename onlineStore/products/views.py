from django.http import Http404
from django.shortcuts import redirect, render , get_object_or_404
from products.models import Product




# List all products
def index(request):
    products = Product.objects.all()
    return render(request, template_name='products/index.html', context={'products': products})


# Show product details
def detail(request, product_id):
    myproduct = get_object_or_404(Product, id = product_id)
    return render(request, template_name='products/product_detail.html', context={'product': myproduct})


# Create a new product (using static image names)
def create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        stock = request.POST.get('stock')
        price = request.POST.get('price')
        image = request.POST.get('image')  
        description = request.POST.get('description')
    
        product = Product(name=name, stock=stock, price=price, image=image, description=description)

        product.save()
        return redirect('products_index')

    return render(request, 'products/product_create.html')
