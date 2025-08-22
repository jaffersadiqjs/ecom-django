from django.shortcuts import render
from .models import Product, Category, Order

def home(request):
    products = Product.objects.filter(in_stock=True)
    return render(request, 'shop/home.html', {'products': products})
