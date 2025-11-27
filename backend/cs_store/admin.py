from django.contrib import admin
from .models import Product, Category, SubCategory, Weapon, Skin

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('get_name', 'price', 'stock', 'stattrak')
    list_filter = ('wear', 'stattrak', 'skin__rarity')  # Removido weapon__subcategory
    search_fields = ('weapon__name', 'skin__name')
    
    def get_name(self, obj):
        return str(obj)
    get_name.short_description = 'Produto'

@admin.register(Weapon)
class WeaponAdmin(admin.ModelAdmin):
    list_display = ('name', 'damage', 'fire_rate', 'magazine_size')  # Removido subcategory
    search_fields = ('name',)

@admin.register(Skin)
class SkinAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'collection')
    list_filter = ('rarity',)
    search_fields = ('name', 'collection')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)