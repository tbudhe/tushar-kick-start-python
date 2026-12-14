from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer
import json

@api_view(["GET", "POST"])
def product_list(request):
    if request.method == "POST":
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    products = Product.objects.all().order_by("id")
    search = request.query_params.get("q")
    if search:
        products = products.filter(name__icontains=search)

    max_price = request.query_params.get("max_price")
    if max_price:
        products = products.filter(price__lte=max_price)
    return Response(ProductSerializer(products, many=True).data)


@api_view(["GET", "PATCH", "DELETE"])
def product_detail(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "PATCH":
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "DELETE":
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    return Response(ProductSerializer(product).data)


@api_view(["POST"])
def restock(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
    amount = request.data.get("amount", 0)
    if amount <= 0:
        return Response({"error": "amount must be positive"}, status=status.HTTP_400_BAD_REQUEST)
    product.stock += amount
    product.save()
    return Response(ProductSerializer(product).data)
