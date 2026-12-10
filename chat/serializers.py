
from rest_framework import serializers
from .models import Product, Expenses, Detail_Expenses


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class ExpensesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expenses
        fields = '__all__'


class DetailExpensesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Detail_Expenses
        fields = '__all__'
