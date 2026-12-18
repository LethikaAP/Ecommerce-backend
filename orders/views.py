
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer


# Get all orders and add order
@api_view(['GET', 'POST'])
def orders(request):

    if request.method == 'GET':
        data = Order.objects.all()
        serializer = OrderSerializer(data, many=True)
        return Response(serializer.data)

    serializer = OrderSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Update order
@api_view(['PUT'])
def update_order(request, id):

    try:
        order = Order.objects.get(id=id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    serializer = OrderSerializer(order, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)


# Delete order
@api_view(['DELETE'])
def delete_order(request, id):

    try:
        order = Order.objects.get(id=id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    order.delete()
    return Response({"message": "Order deleted successfully"})


# Add order item
@api_view(['POST'])
def add_order_item(request):

    serializer = OrderItemSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Get all order items
@api_view(['GET'])
def get_order_items(request):

    data = OrderItem.objects.all()
    serializer = OrderItemSerializer(data, many=True)

    return Response(serializer.data)
@api_view(['PUT'])
def update_order_item(request, id):

    try:
        item = OrderItem.objects.get(id=id)
    except OrderItem.DoesNotExist:
        return Response({"error": "Order item not found"}, status=404)

    serializer = OrderItemSerializer(item, data=request.data)

    if serializer.is_valid():
        item = serializer.save()

        calculate_order_total(item.order)

        return Response(serializer.data)

    return Response(serializer.errors, status=400)
@api_view(['DELETE'])
def delete_order_item(request, id):

    try:
        item = OrderItem.objects.get(id=id)
    except OrderItem.DoesNotExist:
        return Response({"error": "Order item not found"}, status=404)

@api_view(['DELETE'])
def delete_order_item(request, id):

        try:
            item = OrderItem.objects.get(id=id)
        except OrderItem.DoesNotExist:
            return Response({"error": "Order item not found"}, status=404)

        order = item.order
        item.delete()

        calculate_order_total(order)

        return Response({"message": "Order item deleted successfully"})


def calculate_order_total(order):
    items = OrderItem.objects.filter(order=order)

    total = sum(
        item.quantity * item.price
        for item in items
    )

    order.total_amount = total
    order.save()
@api_view(['POST'])
def add_order_item(request):

    serializer = OrderItemSerializer(data=request.data)

    if serializer.is_valid():
        item = serializer.save()

        calculate_order_total(item.order)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['GET'])
def get_order_items_by_order(request, id):

    data = OrderItem.objects.filter(order_id=id)
    serializer = OrderItemSerializer(data, many=True)

    return Response(serializer.data)
@api_view(['PATCH'])
def cancel_order(request, id):

    try:
        order = Order.objects.get(id=id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    order.order_status = 'CANCELLED'
    order.save()

    return Response({
        "message": "Order cancelled successfully"
    })
@api_view(['PATCH'])
def update_order_status(request, id):

    try:
        order = Order.objects.get(id=id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    order.order_status = request.data.get('order_status')
    order.save()

    return Response({
        "message": "Order status updated successfully",
        "order_status": order.order_status
    })
@api_view(['GET'])
def get_order_by_id(request, id):

    try:
        order = Order.objects.get(id=id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    serializer = OrderSerializer(order)
    return Response(serializer.data)
@api_view(['GET'])
def get_orders_by_user(request, user_id):

    data = Order.objects.filter(user_id=user_id)
    serializer = OrderSerializer(data, many=True)

    return Response(serializer.data)
@api_view(['GET'])
def get_orders_by_status(request, status):

    data = Order.objects.filter(order_status=status.upper())
    serializer = OrderSerializer(data, many=True)

    return Response(serializer.data)