# from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Transaction
from .serializers import TransactionSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from users.permissions import IsAdmin, IsAnalyst, IsViewer
from django.contrib.auth import get_user_model
User = get_user_model()

# Create your views here.

class TransactionViewSet(ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    
    def get_permissions(self):
        if self.action in ['create', 'update', 'destroy']:
            if self.request.user.role == 'admin':
                return [IsAuthenticated()]
            return [IsAdmin()]
        return [IsAuthenticated()]

    
    def get_queryset(self):
        if self.request.user.role == 'admin':
            return Transaction.objects.all()
        elif self.request.user.role == 'analyst':
            return Transaction.objects.all()  
        return Transaction.objects.filter(user=self.request.user)
    
    
    # def perform_create(self, serializer):
    #     user_id = self.request.data.get("user")

    #     if user_id:
    #         try:
    #             user = User.objects.get(id=user_id)
    #             serializer.save(user=user)
    #         except User.DoesNotExist:
    #             serializer.save(user=self.request.user)
    #     else:
    #         serializer.save(user=self.request.user)
    
    def perform_create(self, serializer):
        if self.request.user.role == 'admin':
            user_id = self.request.data.get("user")
            user = User.objects.filter(id=user_id).first()
            if not user:
                raise ValidationError("User not found")
            serializer.save(user=user)
        else:
            serializer.save(user=self.request.user)