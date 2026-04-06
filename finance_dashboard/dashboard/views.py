# from django.shortcuts import render
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from finance.models import Transaction
# from django.db.models import Sum
# from rest_framework.permissions import IsAuthenticated
# from users.permissions import IsAnalyst

# class DashboardView(APIView):
#     permission_classes = [IsAuthenticated, IsAnalyst]
    
#     def get(self, request):
        
#         user = request.user
#         if user.role == 'admin':
#             transactions = Transaction.objects.all()
#         else:
#             transactions = Transaction.objects.filter(user=user)

        
#         income = Transaction.objects.filter(user=user,type='income')\
#             .aggregate(Sum('amount'))['amount__sum'] or 0   # eska use kr ke hm sbhu user ka dashboard sapret kr rhe hai 
#         expense = Transaction.objects.filter(user=user,type='expense')\
#             .aggregate(Sum('amount'))['amount__sum'] or 0

#         return Response({
#             "total_income": income,
#             "total_expense": expense,
#             "net_balance": income - expense
#         })


from rest_framework.views import APIView
from rest_framework.response import Response
from finance.models import Transaction
from django.db.models import Sum
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsAnalyst

class DashboardView(APIView):
    permission_classes = [IsAuthenticated, IsAnalyst]

    def get(self, request):
        user = request.user
        user_id = request.query_params.get('user')  # 

      
        if user.role == 'admin':
            if user_id:
                transactions = Transaction.objects.filter(user_id=user_id)
            else:
                transactions = Transaction.objects.all()

       
        elif user.role == 'analyst':
            if user_id:
                transactions = Transaction.objects.filter(user_id=user_id)
            else:
                transactions = Transaction.objects.filter(user=user)

        else:
            return Response({"error": "Not allowed"}, status=403)

        income = transactions.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = transactions.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        })
   
       