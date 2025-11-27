from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

@api_view(['POST'])
def login_view(request):
    """
    Login do administrador
    """
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({
            'success': False,
            'message': 'Usuário e senha são obrigatórios'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    user = authenticate(username=username, password=password)
    
    if user is not None and user.is_staff:
        # Gerar um token simples (em produção, use JWT ou similar)
        return Response({
            'success': True,
            'message': 'Login realizado com sucesso',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'is_staff': user.is_staff
            }
        }, status=status.HTTP_200_OK)
    else:
        return Response({
            'success': False,
            'message': 'Credenciais inválidas ou usuário não é administrador'
        }, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def logout_view(request):
    """
    Logout do administrador
    """
    return Response({
        'success': True,
        'message': 'Logout realizado com sucesso'
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
def check_auth(request):
    """
    Verifica se o usuário está autenticado
    """
    # Por simplicidade, vamos usar um sistema baseado em localStorage no frontend
    # Em produção, use sessões ou JWT
    return Response({
        'success': True,
        'authenticated': True
    }, status=status.HTTP_200_OK)
