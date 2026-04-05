from django import views
from django.http import HttpResponse
from django.shortcuts import render

from products.models import Product


def product_list(request):
    products = Product.objects.all()
    # image_url = "https://framerusercontent.com/images/asOarCGpeP6Gl17sGLG1MQeUQJ4.png?width=1500&height=1500"
    # products = [
    #     {
    #         "name": f"Classic Tee {index}",
    #         "price": f"{45 + index * 5}",
    #         "image": image_url,
    #         "currency-symbol":"RS"
    #     }
    #     for index in range(1, 9)
    # ]
    return render(request, "product-page.html", context={"products": products})
