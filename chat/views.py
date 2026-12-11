from rest_framework import generics
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated,  IsAdminUser
from users.views import FinanceJWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.authentication import TokenAuthentication, SessionAuthentication, BasicAuthentication, BaseAuthentication
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import permissions, viewsets
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import ProductSerializer,ExpensesSerializer, DetailExpensesSerializer
from .models import Product, Expenses, Detail_Expenses
import jwt  
from .services import create_document







# Create your views here.

class ChatViewSet(viewsets.ModelViewSet):
    http_method_names = ['get', 'post']


    serializer_class = ProductSerializer
    # recibe request -> valida token -> obtiene user -> construye request.user
    authentication_classes = [FinanceJWTAuthentication]
    #averigua si request.user esta autehticado
    permission_classes = [IsAuthenticated]

    queryset = Product.objects.all()

    def get_queryset(self):
        user = self.request.user
        queryset = Product.objects.filter(user = user)

        return queryset
    
    

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        #data load
        documents = create_document(queryset)

        print("Cantidad de documentos:", len(documents))

        if documents:
            print("Primer documento:", documents[0].page_content)
            print("Metadata:", documents[0].metadata)

        return super().list(request, *args, **kwargs)    


        