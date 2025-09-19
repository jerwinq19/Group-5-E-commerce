from django.shortcuts import render
from .models import Product

def HomeView(request):
    products = Product.objects.all()[:4]
    
    product_img = [
        'images/product-earbuds.jpg',
        'images/product-watch.jpg',
        'images/product-bag.jpg',
        'images/product-phone.jpg'
    ]
    
    for i, product in enumerate(products):
        product.image = product_img[i]
    
    return render(request,'landing_page/home.html', {
        "products": products,
        "stars": range(5),
        "product_image": product_img
    })