from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Order
from .serializers import OrderSerializer
from django.forms.models import model_to_dict

@api_view(["GET", "POST"])
def order_list(request):
    if request.method == "GET":
        orders = Order.objects.all()
        status_filter = request.query_params.get("status")
        print(f"status_filter: {status_filter}")
        if status_filter:
            orders = orders.filter(status=status_filter)
        return Response(OrderSerializer(orders, many=True).data)

    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def order_detail(request, pk):
    try:
        order = Order.objects.get(pk=pk)
    except Order.DoesNotExist:
        return Response({"Error": "Order Not Found"},status=status.HTTP_404_NOT_FOUND)
    return Response(OrderSerializer(order).data)


@api_view(["POST"])
def cancel_order(request, pk):
    try:
        print(f"cancel_order before ->order: {pk} ")
        order = Order.objects.get(pk=pk)
        print(f"cancel_order->order: {model_to_dict(order)} ")
    except Order.DoesNotExist:
        return Response({"Error": "Order Not Found"}, status=status.HTTP_404_NOT_FOUND)
    if not order:
        return Response({"Error": "Order Not Found"}, status=status.HTTP_404_NOT_FOUND)
    if order.status == "SHIPPED":
        return Response(
            {"Error": "Shipped orders cannot be cancelled"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    order.status = "CANCELLED"
    order.save()
    return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)