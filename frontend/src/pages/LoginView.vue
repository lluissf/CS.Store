<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import axios from '@/Plugins/axios'
import Modal from '@/components/Modal.vue'

const router = useRouter()
const authStore = useAuthStore()

const username = ref('')
const password = ref('')
const loading = ref(false)

// Modal
const showModal = ref(false)
const modalConfig = ref({
  title: '',
  message: '',
  type: 'info'
})

const handleLogin = async () => {
  if (!username.value || !password.value) {
    modalConfig.value = {
      title: 'Campos Obrigatórios',
      message: 'Por favor, preencha usuário e senha',
      type: 'warning'
    }
    showModal.value = true
    return
  }

  loading.value = true

  try {
    const response = await axios.post('/login/', {
      username: username.value,
      password: password.value
    })

    if (response.data.success) {
      authStore.login(response.data.user)
      router.push('/admin')
    } else {
      modalConfig.value = {
        title: 'Erro no Login',
        message: response.data.message || 'Credenciais inválidas',
        type: 'error'
      }
      showModal.value = true
    }
  } catch (error) {
    console.error('Erro ao fazer login:', error)
    modalConfig.value = {
      title: 'Erro',
      message: error.response?.data?.message || 'Erro ao fazer login. Verifique suas credenciais.',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="login-page">
    <Modal 
      :show="showModal"
      :title="modalConfig.title"
      :message="modalConfig.message"
      :type="modalConfig.type"
      @close="showModal = false"
    />

    <div class="login-container">
      <div class="login-card">
        <div class="login-header">
          <div class="login-icon">
            <i class="fas fa-shield-alt"></i>
          </div>
          <h1>Área do Administrador</h1>
          <p>Faça login para acessar o painel</p>
        </div>

        <form @submit.prevent="handleLogin" class="login-form">
          <div class="form-group">
            <label>
              <i class="fas fa-user"></i>
              Usuário
            </label>
            <input 
              type="text" 
              v-model="username"
              placeholder="Digite seu usuário"
              autocomplete="username"
              required
            />
          </div>

          <div class="form-group">
            <label>
              <i class="fas fa-lock"></i>
              Senha
            </label>
            <input 
              type="password" 
              v-model="password"
              placeholder="Digite sua senha"
              autocomplete="current-password"
              required
            />
          </div>

          <button 
            type="submit" 
            class="btn-login"
            :disabled="loading"
          >
            <i class="fas fa-sign-in-alt"></i>
            {{ loading ? 'Entrando...' : 'Entrar' }}
          </button>
        </form>

        <div class="login-footer">
          <router-link to="/" class="back-link">
            <i class="fas fa-arrow-left"></i>
            Voltar para a loja
          </router-link>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.login-container {
  width: 100%;
  max-width: 450px;
}

.login-card {
  background: white;
  border-radius: 16px;
  padding: 3rem;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  animation: slideUp 0.4s ease;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.login-header {
  text-align: center;
  margin-bottom: 2rem;
}

.login-icon {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.login-icon i {
  font-size: 2.5rem;
  color: white;
}

.login-header h1 {
  font-size: 2rem;
  color: #333;
  margin-bottom: 0.5rem;
  font-weight: 700;
}

.login-header p {
  color: #6b7280;
  font-size: 1rem;
}

.login-form {
  margin-bottom: 2rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  color: #374151;
  font-weight: 600;
  font-size: 0.95rem;
}

.form-group label i {
  color: #7c3aed;
}

.form-group input {
  width: 100%;
  padding: 0.9rem;
  border: 2px solid #e5e7eb;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.2s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #7c3aed;
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1);
}

.btn-login {
  width: 100%;
  padding: 1rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.btn-login:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(124, 58, 237, 0.3);
}

.btn-login:active:not(:disabled) {
  transform: translateY(0);
}

.btn-login:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.login-footer {
  text-align: center;
  padding-top: 1.5rem;
  border-top: 1px solid #e5e7eb;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: #6b7280;
  text-decoration: none;
  font-weight: 500;
  transition: all 0.2s ease;
}

.back-link:hover {
  color: #7c3aed;
}

/* Responsividade */
@media (max-width: 768px) {
  .login-card {
    padding: 2rem;
  }

  .login-header h1 {
    font-size: 1.75rem;
  }

  .login-icon {
    width: 70px;
    height: 70px;
  }

  .login-icon i {
    font-size: 2rem;
  }
}
</style>
