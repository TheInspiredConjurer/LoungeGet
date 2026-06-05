# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth import aauthenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer

User = get_user_model()


@api_view(["POST"])
@permission_classes([AllowAny])
def RegisterUser(request):
  
  email = request.data.get("email")
  password = request.data.get("password")
  
  if request.data.get("admin_code") is not None:
    adminCode = request.data.get("admin_code")
    serializer = RegisterSerializer(data = request.data, context={"admin_code": adminCode})
    if serializer.is_valid():
      try:
        validate_password(serializer.validated_data["password"])
      except ValidationError as e:
        return Response({"password": e.messages},status=status.HTTP_400_BAD_REQUEST)
        
      u = User.objects.create_superuser(email=serializer.validated_data['email'], password=serializer.validated_data['password'], admin_code=serializer.validated_data['admin_code'])

      return Response(data={"message": "Admin User Successfully Registered"}, status=status.HTTP_201_CREATED)
    else:
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

  else:
    serializer = RegisterSerializer(data = request.data)
    if serializer.is_valid():
      try:
        validate_password(serializer.validated_data["password"])
      except ValidationError as e:
        return Response({"password": e.messages},status=status.HTTP_400_BAD_REQUEST)
      u = User.objects.create_user(email = serializer.validated_data['email'], password=serializer.validated_data['password'])
      return Response(data={"message": "User Successfully Registered"}, status=status.HTTP_201_CREATED)
    else:
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

  
    

