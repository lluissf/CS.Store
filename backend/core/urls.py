"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from cs_store.views import ProductViewSet, CategoryViewSet, WeaponViewSet, SkinViewSet
from cs_store.auth_views import login_view, logout_view, check_auth

from django.conf import settings
from django.conf.urls.static import static
# Criando o router
router = DefaultRouter()
router.register(r'produtos', ProductViewSet, basename='produto') 
router.register(r'categorias', CategoryViewSet, basename='categoria')
router.register(r'armas', WeaponViewSet, basename='arma')
router.register(r'skins', SkinViewSet, basename='skin')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/login/', login_view, name='login'),
    path('api/logout/', logout_view, name='logout'),
    path('api/check-auth/', check_auth, name='check-auth'),
]
# Servir arquivos de media em desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)