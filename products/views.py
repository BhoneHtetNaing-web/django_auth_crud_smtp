from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

@login_required
def product_create(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price']
        )
        messages.success(request, 'Product created successfully.')
        return redirect('product_list')
    return render(request, 'products/product_form.html')

@login_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.save()
        messages.success(request, 'Product updated successfully.')
        return redirect('product_list')
    return render(request, 'products/product_form.html', {'product': product})

@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        messages.warning(request, 'Product deleted successfully.')
        return redirect('product_list')

    return render(request, 'products/product_confirm_delete.html', {'product': product})