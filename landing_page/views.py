from django.shortcuts import render
from .models import Product

def HomeView(request):
    products = Product.objects.all()[:4]
    
    return render(request,'landing_page/home.html', {
        "products": products,
        "stars": range(5)
    })