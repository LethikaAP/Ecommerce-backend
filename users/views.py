from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import RegisterSerializer
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import AddressSerializer
from .models import Address
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
@api_view(['POST'])
def register_user(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {
                'message': 'Customer registered successfully'
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['POST'])
def login_user(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(
        username=username,
        password=password
    )

    if user is not None:

        refresh = RefreshToken.for_user(user)

        return Response({
            'message': 'Login successful',
            'refresh': str(refresh),
            'access': str(refresh.access_token)
        })

    return Response(
        {'error': 'Invalid username or password'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['POST'])
def add_address(request):

    serializer = AddressSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response({
            'message': 'Address added successfully'
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
@api_view(['GET'])
def get_address(request):

    addresses = Address.objects.all()

    serializer = AddressSerializer(addresses, many=True)

    return Response(serializer.data)

@api_view(['PUT'])
def update_address(request, id):
    try:
        address = Address.objects.get(id=id)
    except Address.DoesNotExist:
        return Response(
            {'error': 'Address not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = AddressSerializer(address, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
@api_view(['DELETE'])
def delete_address(request, id):
    try:
        address = Address.objects.get(id=id)
    except Address.DoesNotExist:
        return Response(
            {'error': 'Address not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    address.delete()

    return Response({'message': 'Address deleted successfully'})
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request,id):

        try:
            refresh_token = request.data.get('refresh')

            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {'message': 'Logout successful'}
            )

        except Exception:
            return Response(
                {'error': 'Invalid refresh token'},
                status=400
            )
