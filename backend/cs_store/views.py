from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from .models import Product, Category, SubCategory, Weapon, Skin
from .serializers import ProductSerializer, CategorySerializer, WeaponSerializer, SkinSerializer
import uuid
from datetime import datetime

class ProductViewSet(viewsets.ModelViewSet):
  queryset = Product.objects.all()
  serializer_class = ProductSerializer
  
  @action(detail=False, methods=['post'], url_path='process-order')
  def process_order(self, request):
    """
    Processa um pedido e atualiza o estoque dos produtos
    """
    try:
      customer = request.data.get('customer', {})
      items = request.data.get('items', [])
      payment_method = request.data.get('payment_method', '')
      total = request.data.get('total', 0)
      
      if not items:
        return Response({
          'success': False,
          'message': 'Nenhum item no pedido'
        }, status=status.HTTP_400_BAD_REQUEST)
      
      # Usar transação para garantir consistência
      with transaction.atomic():
        # Verificar estoque e atualizar
        for item in items:
          product_id = item.get('product_id')
          quantity = item.get('quantity', 0)
          
          try:
            product = Product.objects.select_for_update().get(id=product_id)
            
            # Verificar se há estoque suficiente
            if product.stock < quantity:
              return Response({
                'success': False,
                'message': f'Estoque insuficiente para {product.weapon.name} | {product.skin.name}'
              }, status=status.HTTP_400_BAD_REQUEST)
            
            # Atualizar estoque
            product.stock -= quantity
            product.save()
            
          except Product.DoesNotExist:
            return Response({
              'success': False,
              'message': f'Produto com ID {product_id} não encontrado'
            }, status=status.HTTP_404_NOT_FOUND)
        
        # Gerar ID do pedido
        order_id = str(uuid.uuid4())[:8].upper()
        
        # Aqui você poderia salvar o pedido em um modelo Order
        # Por enquanto, apenas retornamos sucesso
        
        return Response({
          'success': True,
          'order_id': order_id,
          'message': 'Pedido processado com sucesso'
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
      return Response({
        'success': False,
        'message': str(e)
      }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class CategoryViewSet(viewsets.ModelViewSet):
  queryset = Category.objects.all()
  serializer_class = CategorySerializer
 
class WeaponViewSet(viewsets.ModelViewSet):
  queryset = Weapon.objects.all()
  serializer_class = WeaponSerializer

class SkinViewSet(viewsets.ModelViewSet):
    queryset = Skin.objects.all()
    serializer_class = SkinSerializer