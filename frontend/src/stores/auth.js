import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const isAuthenticated = ref(false)

  // Carregar do localStorage ao iniciar
  const loadAuth = () => {
    const savedUser = localStorage.getItem('admin_user')
    if (savedUser) {
      try {
        user.value = JSON.parse(savedUser)
        isAuthenticated.value = true
      } catch (e) {
        console.error('Erro ao carregar usuário:', e)
        logout()
      }
    }
  }

  const login = (userData) => {
    user.value = userData
    isAuthenticated.value = true
    localStorage.setItem('admin_user', JSON.stringify(userData))
  }

  const logout = () => {
    user.value = null
    isAuthenticated.value = false
    localStorage.removeItem('admin_user')
  }

  const isAdmin = () => {
    return isAuthenticated.value && user.value?.is_staff === true
  }

  // Carregar ao inicializar
  loadAuth()

  return {
    user,
    isAuthenticated,
    login,
    logout,
    isAdmin
  }
})
