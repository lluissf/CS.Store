# 🎮 CS Store - Loja de Skins de Counter-Strike 2

<div align="center">

![CS Store Banner](https://img.shields.io/badge/CS2-Store-7c3aed?style=for-the-badge&logo=counter-strike&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js-3.x-4FC08D?style=for-the-badge&logo=vue.js&logoColor=white)
![Django](https://img.shields.io/badge/Django-REST-092E20?style=for-the-badge&logo=django&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

*E-commerce completo de skins de Counter-Strike 2 desenvolvido como projeto acadêmico*

[Demo](#) • [Documentação](#funcionalidades) • [Instalação](#instalação)

</div>

---

## 📋 Sobre o Projeto

A **CS Store** é uma plataforma de e-commerce desenvolvida para a disciplina de **Desenvolvimento Web II** do curso de Bacharelado em Sistemas de Informação do IFC Campus Araquari. O projeto implementa um sistema completo de compra e venda de skins de Counter-Strike 2, integrando tecnologias modernas de front-end e back-end.

### 🎯 Objetivos

- Desenvolver uma aplicação web full-stack moderna e escalável
- Implementar integração entre Vue.js 3 e Django REST Framework
- Criar um sistema completo de e-commerce com gerenciamento de estoque
- Aplicar boas práticas de desenvolvimento e arquitetura de software

---

## ✨ Funcionalidades

### 🛒 Para Usuários

- **Catálogo de Produtos**
  - Visualização de skins com imagens, preços e informações detalhadas
  - Filtros por arma, tipo de desgaste e raridade
  - Ordenação por preço e raridade
  - Sistema de busca por nome

- **Carrinho de Compras**
  - Adicionar/remover produtos
  - Controle de quantidade com validação de estoque
  - Cálculo automático do total
  - Persistência dos itens

- **Checkout Completo**
  - Sistema de 3 etapas (Dados Pessoais → Pagamento → Confirmação)
  - Validação de campos em tempo real
  - Formatação automática de telefone e CPF
  - Suporte a múltiplas formas de pagamento (Cartão, PIX, Boleto)
  - Confirmação visual com ID do pedido

### 🔐 Para Administradores

- **Painel Administrativo**
  - Sistema de login seguro
  - Dashboard com gerenciamento completo

- **Gerenciamento de Produtos**
  - Cadastro, edição e exclusão de produtos
  - Upload de imagens
  - Campos: arma, skin, desgaste, float value, StatTrak, preço, estoque

- **Gerenciamento de Armas**
  - Cadastro de novas armas
  - Associação com categorias

- **Gerenciamento de Skins**
  - Cadastro de novas skins
  - Definição de raridade e coleção

- **Controle de Estoque**
  - Atualização automática após compras
  - Validação de disponibilidade em tempo real

### 🎨 Interface

- Design minimalista e moderno
- Paleta de cores roxa (#7c3aed)
- Totalmente responsivo (mobile-first)
- Ícones Font Awesome
- Modais customizados para feedback
- Animações suaves e transições

---

## 🛠️ Tecnologias Utilizadas

### Frontend
- **Vue.js 3** - Framework progressivo JavaScript
- **Vue Router** - Roteamento SPA
- **Pinia** - Gerenciamento de estado
- **Axios** - Cliente HTTP
- **Vite** - Build tool
- **Font Awesome** - Biblioteca de ícones

### Backend
- **Django 5.x** - Framework web Python
- **Django REST Framework** - API RESTful
- **SQLite** - Banco de dados (desenvolvimento)
- **Pillow** - Processamento de imagens

### Ferramentas
- **Git** - Controle de versão
- **VS Code** - Editor de código
- **PowerShell** - Terminal

---

## 📦 Instalação

### Pré-requisitos

- Python 3.10+
- Node.js 18+
- pip (gerenciador de pacotes Python)
- npm (gerenciador de pacotes Node.js)

### Backend (Django)

```powershell
# Navegar para a pasta backend
cd backend

# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Instalar dependências
pip install -r requirements.txt

# Aplicar migrações do banco de dados
python manage.py makemigrations
python manage.py migrate

# Criar superusuário admin (opcional)
python create_admin.py
# Credenciais padrão: username=csadmin, password=admin123

# Popular banco de dados com produtos de exemplo (opcional)

# Iniciar servidor de desenvolvimento
python manage.py runserver
```

O backend estará disponível em: `http://localhost:8000`

### Frontend (Vue.js)

```powershell
# Navegar para a pasta frontend
cd frontend

# Instalar dependências
npm install

# Iniciar servidor de desenvolvimento
npm run dev
```

O frontend estará disponível em: `http://localhost:5173`

---

## 🚀 Uso

### Acessar a Loja

1. Abra o navegador em `http://localhost:5173`
2. Navegue pelo catálogo de skins
3. Use filtros e busca para encontrar produtos
4. Adicione itens ao carrinho
5. Finalize a compra no checkout

### Acessar o Painel Admin

1. Acesse `http://localhost:5173/login`
2. Faça login com as credenciais:
   - **Usuário:** `csadmin`
   - **Senha:** `admin123`
3. Gerencie produtos, armas e skins nas abas disponíveis

---

## 📁 Estrutura do Projeto

```
CS_Store/
├── backend/                    # Django Backend
│   ├── core/                   # Configurações do projeto
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── cs_store/              # App principal
│   │   ├── models.py          # Modelos (Product, Weapon, Skin)
│   │   ├── serializers.py     # Serializers DRF
│   │   ├── views.py           # ViewSets e endpoints
│   │   ├── admin.py           # Admin do Django
│   │   └── management/        # Comandos personalizados
│   ├── media/                 # Upload de imagens
│   ├── db.sqlite3             # Banco de dados
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/                   # Vue.js Frontend
│   ├── src/
│   │   ├── assets/            # CSS, imagens, fontes
│   │   ├── components/        # Componentes reutilizáveis
│   │   │   ├── Navbar.vue
│   │   │   ├── Footer.vue
│   │   │   ├── SkinCard.vue
│   │   │   └── Modal.vue
│   │   ├── pages/             # Páginas da aplicação
│   │   │   ├── HomeView.vue
│   │   │   ├── AdminView.vue
│   │   │   ├── CheckoutView.vue
│   │   │   ├── ContatoView.vue
│   │   │   ├── SobreView.vue
│   │   │   └── PoliticasView.vue
│   │   ├── stores/            # Pinia stores
│   │   │   ├── cart.js
│   │   │   └── auth.js
│   │   ├── router/            # Configuração de rotas
│   │   ├── Plugins/           # Axios configurado
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/                # Arquivos estáticos
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## 🔌 API Endpoints

### Produtos
- `GET /api/produtos/` - Listar todos os produtos
- `POST /api/produtos/` - Criar novo produto
- `GET /api/produtos/{id}/` - Obter produto específico
- `PUT /api/produtos/{id}/` - Atualizar produto
- `DELETE /api/produtos/{id}/` - Deletar produto
- `POST /api/produtos/process-order/` - Processar pedido

### Armas
- `GET /api/armas/` - Listar todas as armas
- `POST /api/armas/` - Criar nova arma
- `DELETE /api/armas/{id}/` - Deletar arma

### Skins
- `GET /api/skins/` - Listar todas as skins
- `POST /api/skins/` - Criar nova skin
- `DELETE /api/skins/{id}/` - Deletar skin

### Categorias
- `GET /api/categorias/` - Listar categorias

### Autenticação
- `POST /api/auth/login/` - Login de admin
- `POST /api/auth/logout/` - Logout
- `GET /api/auth/check/` - Verificar autenticação

---

## 🎨 Screenshots

### Página Inicial
Interface minimalista com catálogo de produtos, filtros avançados e busca.

### Carrinho de Compras
Gerenciamento de itens com validação de estoque em tempo real.

### Checkout
Sistema de 3 etapas com validação completa e múltiplas formas de pagamento.

### Painel Admin
Dashboard com gerenciamento completo de produtos, armas e skins.

---

## 👥 Equipe de Desenvolvimento

- **Luís Felipe Ferreira da Silva** - [@lluissf](https://github.com/lluissf)
- **José Enio Segundo** - [@JoseEnioSegundo](https://github.com/JoseEnioSegundo)
- **Tomas Locatelli** - [@tom-locatelli47](https://github.com/tom-locatelli47)

---

## 📝 Licença

Este projeto foi desenvolvido para fins acadêmicos como parte da disciplina de Desenvolvimento Web II do curso de Bacharelado em Sistemas de Informação do IFC Campus Araquari.

---

## 🙏 Agradecimentos

- IFC Campus Araquari
- Professor da disciplina de Desenvolvimento Web II
- Comunidade Vue.js e Django

---

## 📞 Contato

Para dúvidas ou sugestões sobre o projeto:

- 📧 Email: privacidade@csstore.com
- 🌐 Website: [CS Store](#)

---

<div align="center">

**Desenvolvido com 💜 por estudantes do IFC Araquari**

⭐ Se este projeto foi útil, deixe uma estrela!

</div>