from rest_framework import generics, status
from django.contrib.auth.models import User
from rest_framework.views import APIView
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from pay2process import serializers as pay2process_serializer
from aamarpay import utils as backend_utils
from django.contrib.auth import authenticate


# User Registration View
class RegisterView(generics.CreateAPIView):
    serializer_class = pay2process_serializer.RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        data = request.data

        username = data.get('username')
        password = data.get('password')
        password2 = data.get('password2')
        email = data.get('email', '')
        first_name = data.get('first_name', '')
        last_name = data.get('last_name', '')

        # Validation
        if not username:
            return backend_utils.api_response(False, "Username is required", status=status.HTTP_400_BAD_REQUEST)

        if not password:
            return backend_utils.api_response(False, "Password is required", status=status.HTTP_400_BAD_REQUEST)

        if password != password2:
            return backend_utils.api_response(False, "Passwords do not match", status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return backend_utils.api_response(False, "Username already exists", status=status.HTTP_400_BAD_REQUEST)

        try:
            validate_password(password)
        except Exception as e:
            return backend_utils.api_response(False, str(e), status=status.HTTP_400_BAD_REQUEST)

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        result = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name
        }

        return backend_utils.api_response(True, "User registered successfully", result, status=status.HTTP_201_CREATED)


# user Loggin View
class LoginView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = pay2process_serializer.LoginSerializer(data=request.data)
        if not serializer.is_valid():
            return backend_utils.api_response(False, "Validation error", serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(request, username=username, password=password)
        if user is None:
            return backend_utils.api_response(False, "Invalid username or password", status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        result = {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }

        return backend_utils.api_response(True, "Login successful", result, status=status.HTTP_200_OK)





from django.shortcuts import render
from django.views.generic import TemplateView

def register_page(request):
    return render(request, "pay2process/register.html")

def login_page(request):
    return render(request, "pay2process/login.html")

def dashboard_page(request):
    return render(request, "pay2process/dashboard.html")



