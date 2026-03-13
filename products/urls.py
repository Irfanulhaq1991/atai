from django.urls import path

from products.views import ProductView

urlpatterns = [
    path('', ProductView.product_list, name='product_list'),
]