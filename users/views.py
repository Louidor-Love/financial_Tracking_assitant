from rest_framework import generics
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated,  IsAdminUser
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.authentication import TokenAuthentication, SessionAuthentication, BasicAuthentication, BaseAuthentication
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import UserSerializer
from django.contrib.auth.models import User
import jwt  





# Create your views here.



class FinanceJWTAuthentication(BaseAuthentication):
        def authenticate(self, request):

            #sacar el token de cookie de chrome
            token = request.COOKIES.get("access_token")
            if not token:
                return None
            
            # decodificar el token recibido con jwt
            try:
                payload = jwt.decode(token,settings.SECRET_KEY,algorithms = ["HS256"])
            except jwt.ExpiredSignatureError:
                # token vencido
                raise AuthenticationFailed("Token expired")
            except jwt.InvalidTokenError:
                # token inválido/firma incorrecta
                raise AuthenticationFailed("Invalid token")
            
            # sacar user_id
            try:
                user_id = payload["user_id"]
                # buscar usuario en Db
                user = User.objects.get(pk = user_id)
            # usuario no encontrado
            except User.DoesNotExist:
                return AuthenticationFailed("User not found")
            
            return (user,token)


           
            

        
        
    
