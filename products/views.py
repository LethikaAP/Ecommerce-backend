from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Products
from .serializers import ProductsSerializer


@api_view(['GET', 'POST'])
def products(request):

    if request.method == 'GET':
        data = Products.objects.filter(is_deleted=False)
        serializer = ProductsSerializer(data, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProductsSerializer(data=request.data)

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

@api_view(['PUT'])
def update_product(request, id):
        try:
            product = Products.objects.get(id=id, is_deleted=False)
        except Products.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductsSerializer(product, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)
# Create your views here.
@api_view(['DELETE'])
def delete_product(request, id):
    try:
        product = Products.objects.get(id=id, is_deleted=False)
    except Products.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)

    product.is_deleted = True
    product.save()

    return Response({"message": "Product deleted successfully"})