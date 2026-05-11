from rest_framework.decorators import api_view
from rest_framework.response import Response



# Create your views here.

@api_view(['POST'])
def signin (request):
    return Response({})


@api_view(['POST'])
def signup (request):
    return Response({})


@api_view(['POST'])
def logout (request):
    return Response({})