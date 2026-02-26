from rest_framework.viewsets import ModelViewSet
from .models import Expense
from .serializers import ExpenseSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum
import requests


class ExpenseViewSet(ModelViewSet):

    queryset = Expense.objects.all().order_by('-date')

    serializer_class = ExpenseSerializer


@api_view(['GET'])
def summary(request):

    total = Expense.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0

    categories = Expense.objects.values(
        'category'
    ).annotate(
        total=Sum('amount')
    )

    return Response({
        "total": total,
        "categories": categories
    })


@api_view(['GET'])
def currency(request):

    r = requests.get(
    "https://api.exchangerate-api.com/v4/latest/USD"
    )

    return Response(r.json())