import axios from 'axios'

// Configurar base URL da API
const apiUrl = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api'

const axiosInstance = axios.create({
  baseURL: apiUrl,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Interceptor para requisições
axiosInstance.interceptors.request.use(
  (config) => {
    // Adicionar token ou outras configurações aqui se necessário
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Interceptor para respostas
axiosInstance.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    // Tratamento de erros global
    console.error('Erro na requisição:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

// URL base para acessar arquivos de media
export const MEDIA_URL = 'http://127.0.0.1:8000'

export default axiosInstance