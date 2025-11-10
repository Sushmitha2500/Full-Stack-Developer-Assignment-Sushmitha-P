from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status, permissions
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import UserSerializer

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_view(request):
    data = request.data
    if User.objects.filter(username=data.get('username')).exists():
        return Response({'detail':'User exists'}, status=status.HTTP_400_BAD_REQUEST)
    u = User.objects.create_user(username=data.get('username'), email=data.get('email'), password=data.get('password'))
    return Response(UserSerializer(u).data, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def token_obtain_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if not user:
        return Response({'detail':'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    refresh = RefreshToken.for_user(user)
    return Response({'access':str(refresh.access_token),'refresh':str(refresh),'user':UserSerializer(user).data})
