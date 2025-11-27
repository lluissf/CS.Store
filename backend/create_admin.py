#!/usr/bin/env python
"""
Script para criar um superusuário admin
Execute no PowerShell: python create_admin.py
"""

import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User

username = 'csadmin'
email = 'admin@csstore.com'
password = 'admin123'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f'✅ Superusuário {username} criado com sucesso!')
    print(f'Username: {username}')
    print(f'Password: {password}')
else:
    print(f'⚠️  Usuário {username} já existe!')
    print(f'Username: {username}')
    print(f'Password: {password}')

