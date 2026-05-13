from rest_framework import generics
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated,  IsAdminUser
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import UserSerializer
from django.contrib.auth.models import User




# Create your views here.

@api_view(['POST'])
def login (request):
    user = get_object_or_404(User, username = request.data['username'])

    if not user.check_password(request.data['password']):
        return Response ({"error": "invalida password"},   status= status.HTTP_400_BAD_REQUEST)
    
    token, created = Token.objects.get_or_create(user=user)
    serializer = UserSerializer(instance = user)
    
    return Response({"token": token.key, "user": serializer.data}, status= status.HTTP_201_CREATED)
    

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def login_auth (request):
    print(request.user)
       
    return Response("You are login with {}".format(request.user.username), status= status.HTTP_201_CREATED)



class FinanceJWTAuthentication(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]

    def list(self, request):
        # Note the use of `get_queryset()` instead of `self.queryset`
        queryset = self.get_queryset()
        serializer = UserSerializer(queryset, many=True)
        return Response(serializer.data)
    

# users/authentication.py

# PASO 1:
# importar la clase base de autenticación de DRF
# (la clase que te permite crear autenticación personalizada)

# PASO 2:
# importar las excepciones de autenticación necesarias
# para lanzar errores si el token es inválido

# PASO 3:
# importar librerías JWT necesarias
# (decode, errores de expiración, token inválido, etc)

# PASO 4:
# importar el modelo User
# para buscar el usuario usando el user_id del token

# PASO 5:
# importar settings/env variables
# para usar SECRET_KEY o JWT_SECRET_KEY


class FinanceJWTAuthentication(...):
    
    """
    Clase reutilizable para autenticar usuarios
    mediante JWT emitido desde Finance Service.
    """

    # PASO 6:
    # crear método authenticate(self, request)
    #
    # ESTE es el corazón de la autenticación.
    #
    # DRF ejecutará este método automáticamente
    # ANTES de entrar a la vista.


    def authenticate(self, request):

        # PASO 7:
        # obtener token desde request
        #
        # decidir si leer:
        # - desde cookies
        # - desde Authorization Header
        #
        # en tu arquitectura:
        # probablemente desde cookies


        # PASO 8:
        # verificar si el token existe
        #
        # si NO existe:
        # retornar None
        #
        # eso significa:
        # "usuario no autenticado"


        # PASO 9:
        # decodificar JWT
        #
        # validar:
        # - firma
        # - expiración
        # - algoritmo
        #
        # acá obtendrás el payload


        # PASO 10:
        # manejar errores JWT
        #
        # ejemplo:
        # - token expirado
        # - token inválido
        # - firma incorrecta
        #
        # lanzar AuthenticationFailed()


        # PASO 11:
        # obtener user_id desde payload JWT
        #
        # normalmente:
        # payload['user_id']


        # PASO 12:
        # buscar usuario en DB
        #
        # usar modelo User
        #
        # validar que exista


        # PASO 13:
        # si usuario no existe:
        # lanzar AuthenticationFailed


        # PASO 14:
        # retornar:
        # (user, token)
        #
        # MUY IMPORTANTE:
        # DRF automáticamente hará:
        #
        # request.user = user
        # request.auth = token    