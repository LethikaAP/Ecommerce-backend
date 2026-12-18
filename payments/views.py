from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Payments
from .serializers import PaymentsSerializer


@api_view(['GET', 'POST'])
def payments(request):

    if request.method == 'GET':
        data = Payments.objects.all()
        serializer = PaymentsSerializer(data, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = PaymentsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
@api_view(['DELETE'])
def delete_payment(request, id):
    try:
        payment = Payments.objects.get(id=id)
    except Payments.DoesNotExist:
        return Response({"error": "Payment not found"}, status=404)

    payment.delete()

    return Response({"message": "Payment deleted successfully"})
def update_payment(request, id):
    try:
        payment = Payments.objects.get(id=id)
    except Payments.DoesNotExist:
        return Response({"error": "Payment not found"}, status=404)

    serializer = PaymentsSerializer(payment, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)