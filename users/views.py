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
from app.settings import SECRET_KEY






# Create your views here.



class FinanceJWTAuthentication(BaseAuthentication):
        
        def authenticate(self, request):
            print("ENTRO AUTH")

            #sacar el token de cookie de chrome
            token = request.COOKIES.get("access_token")
            #print("los requests")
            #print(request.method)
            #print("los cookies")
            #print(dir(request.COOKIES))

            print("el token es:")
            print(token)
            if not token:
                return None
            
            # decodificar el token recibido con jwt
            try:
                #print("el secrte key es:")
                #print(SECRET_KEY)
                payload = jwt.decode(token,SECRET_KEY,algorithms = ["HS256"])

                print("el payload es:")
                print(payload)
            except jwt.ExpiredSignatureError:
                # token vencido
                print("token vencido")
                raise AuthenticationFailed("Token expired")
            except jwt.InvalidTokenError:
                # token inválido/firma incorrecta
                print("token inválido/firma incorrecta")
                raise AuthenticationFailed("Invalid token")
            
            # sacar user_id
            try:
                user_id = payload["user_id"]
                print(f"el user id es {user_id}")
                # buscar usuario en Db
                user = User.objects.get(pk = user_id)
                print("ususario encntrado")
            # usuario no encontrado
            except User.DoesNotExist:
                raise AuthenticationFailed("User not found")
            
            return (user,token)


class FinanceJWTAuthenticationPrueba(APIView):
    """
    para probar mi conexion
    """
    # recibe request -> valida token -> obtiene user -> construye request.user
    authentication_classes = [FinanceJWTAuthentication]
    #averigua si request.user esta autehticado
    permission_classes = [IsAuthenticated]

    def get(self, request):

 
        return Response("conectado bien cabron")
    

            

        
        
    
