import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import HomeView from '@/pages/HomeView.vue'
import AdicionarSkinView from '@/pages/AdicionarSkinView.vue'
import CarrinhoView from '@/pages/CarrinhoView.vue'
import CheckoutView from '@/pages/CheckoutView.vue'
import AdminView from '@/pages/AdminView.vue'
import LoginView from '@/pages/LoginView.vue'
import SobreView from '@/pages/SobreView.vue'
import PoliticasView from '@/pages/PoliticasView.vue'
import ContatoView from '@/pages/ContatoView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    }, 
    {
      path: '/adicionar-skin',
      name: 'adicionar-skin',
      component: AdicionarSkinView,
    },
    {
      path: '/carrinho',
      name: 'carrinho',
      component: CarrinhoView,
    },
    {
      path: '/checkout',
      name: 'checkout',
      component: CheckoutView,
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
    },
    {
      path: '/admin',
      name: 'admin',
      component: AdminView,
      meta: { requiresAuth: true }
    },
    {
      path: '/sobre',
      name: 'sobre',
      component: SobreView,
    },
    {
      path: '/politicas',
      name: 'politicas',
      component: PoliticasView,
    },
    {
      path: '/contato',
      name: 'contato',
      component: ContatoView,
    },
  ],
})

// Guard de navegação para proteger rotas
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isAdmin()) {
    // Redirecionar para login se tentar acessar área admin sem estar autenticado
    next('/login')
  } else if (to.name === 'login' && authStore.isAdmin()) {
    // Se já está logado e tenta acessar login, redireciona para admin
    next('/admin')
  } else {
    next()
  }
})

export default router
