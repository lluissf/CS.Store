from rest_framework import serializers
from .models import Product, Category, Weapon, Skin
class ProductSerializer(serializers.ModelSerializer):
    weapon_name = serializers.CharField(source='weapon.name', read_only=True)
    weapon_id = serializers.IntegerField(source='weapon.id', read_only=True)
    skin_name = serializers.CharField(source='skin.name', read_only=True)
    skin_id = serializers.IntegerField(source='skin.id', read_only=True)
    skin_rarity = serializers.CharField(source='skin.rarity', read_only=True)
    wear_display = serializers.CharField(source='get_wear_display', read_only=True)
    category_name = serializers.CharField(source='weapon.category.name', read_only=True)
    category_id = serializers.IntegerField(source='weapon.category.id', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'weapon', 'weapon_name', 'weapon_id', 'skin', 'skin_name', 
                  'skin_id', 'skin_rarity', 'wear', 'wear_display', 'float_value', 'stattrak', 
                  'price', 'stock', 'image', 'description', 'category_name', 'category_id']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class WeaponSerializer(serializers.ModelSerializer):
  category_name = serializers.CharField(source='category.name', read_only=True)
  
  class Meta:
      model = Weapon
      fields = ['id', 'name', 'category', 'category_name']

class SkinSerializer(serializers.ModelSerializer):
  class Meta:
      model = Skin
      fields = ['id', 'name', 'rarity', 'collection']