from django import views
from django.http import HttpResponse
from django.shortcuts import render


def product_list(request):
    context = {"data": "Product List new"}
    return render(request, 'cloths.html', context=context)


