from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdmin
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from rest_framework import status

def get_permissions(self):
    if self.action in ['create', 'update', 'destroy']:
        return [IsAdmin()]
    return [IsAuthenticated()]

User = get_user_model()

# class RegisterView(APIView):
#     def post(self, request):
#         username = request.data.get('username')
#         password = request.data.get('password')
#         role = request.data.get('role', 'viewer')

#         if not username or not password:
#             return Response({"error": "Username & password required"}, status=400)

#         user = User.objects.create_user(
#             username=username,
#             password=password,
#             role=role
#         )

#         return Response({"message": "User created successfully"}, status=201)


from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from rest_framework import status

User = get_user_model()


class RegisterView(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        role = request.data.get("role")

        # validation
        if not username or not password or not role:
            return Response({"error": "All fields required"}, status=400)

        if role not in ['admin', 'analyst', 'viewer']:
            return Response({"error": "Invalid role"}, status=400)

        # create user
        user = User.objects.create_user(
            username=username,
            password=password,
            role=role
        )

        return Response({
            "message": "User created successfully",
            "username": user.username,
            "role": user.role
        })