from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductSerializer
from .pagination import ProductPagination

# -------- API VIEW --------
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['name']
    ordering_fields = ['price', 'stock']
    ordering = ['price']


# -------- TEMPLATE VIEW --------
def product_list(request):
    products = Product.objects.all()

    category = request.GET.get('category')
    order = request.GET.get('order')

    if category:
        products = products.filter(category=category)

    if order:
        products = products.order_by(order)

    return render(request, 'products/product_list.html', {
        'products': products
    })
