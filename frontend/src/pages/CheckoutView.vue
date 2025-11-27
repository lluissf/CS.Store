<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useCartStore } from '@/stores/cart'
import axios from '@/Plugins/axios'
import Modal from '@/components/Modal.vue'

const router = useRouter()
const cartStore = useCartStore()

const loading = ref(false)
const step = ref(1) // 1: Dados, 2: Pagamento, 3: Confirmação

// Modal
const showModal = ref(false)
const modalConfig = ref({
  title: '',
  message: '',
  type: 'info',
  confirmText: 'OK',
  showCancel: false
})

// Formulário de dados pessoais
const formData = ref({
  nome: '',
  email: '',
  telefone: '',
  cpf: ''
})

// Dados de pagamento
const paymentData = ref({
  metodo: 'credito', // credito, debito, pix, boleto
  numeroCartao: '',
  nomeCartao: '',
  validade: '',
  cvv: ''
})

const orderSuccess = ref(false)
const orderId = ref(null)
const orderTotal = ref(0) // Salvar o total do pedido

const showAlertModal = (title, message, type = 'info') => {
  modalConfig.value = {
    title,
    message,
    type,
    confirmText: 'OK',
    showCancel: false
  }
  showModal.value = true
}

const formatPrice = (price) => {
  return parseFloat(price).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

const validateStep1 = () => {
  if (!formData.value.nome || !formData.value.email || !formData.value.telefone || !formData.value.cpf) {
    showAlertModal('Campos Obrigatórios', 'Por favor, preencha todos os campos obrigatórios', 'warning')
    return false
  }
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(formData.value.email)) {
    showAlertModal('E-mail Inválido', 'Por favor, insira um e-mail válido', 'error')
    return false
  }
  return true
}

const nextStep = () => {
  if (step.value === 1 && validateStep1()) {
    step.value = 2
  }
}

const previousStep = () => {
  if (step.value > 1) {
    step.value--
  }
}

const processPayment = async () => {
  // Validar dados de pagamento
  if (paymentData.value.metodo === 'credito' || paymentData.value.metodo === 'debito') {
    if (!paymentData.value.numeroCartao || !paymentData.value.nomeCartao || !paymentData.value.validade || !paymentData.value.cvv) {
      showAlertModal('Dados Incompletos', 'Por favor, preencha todos os dados do cartão', 'warning')
      return
    }
  }

  loading.value = true

  try {
    // Preparar pedido
    const order = {
      customer: {
        name: formData.value.nome,
        email: formData.value.email,
        phone: formData.value.telefone,
        cpf: formData.value.cpf
      },
      payment_method: paymentData.value.metodo,
      items: cartStore.items.map(item => ({
        product_id: item.id,
        quantity: item.quantity,
        price: item.price
      })),
      total: cartStore.totalPrice
    }

    // Enviar pedido para o backend
    const response = await axios.post('/produtos/process-order/', order)

    if (response.data.success) {
      orderId.value = response.data.order_id
      orderSuccess.value = true
      orderTotal.value = cartStore.totalPrice // Salvar total antes de limpar o carrinho
      step.value = 3
      
      // Limpar carrinho
      cartStore.clearCart()
    } else {
      showAlertModal('Erro ao Processar', response.data.message || 'Erro desconhecido', 'error')
    }
  } catch (error) {
    console.error('Erro ao processar pagamento:', error)
    if (error.response?.data?.message) {
      showAlertModal('Erro', error.response.data.message, 'error')
    } else {
      showAlertModal('Erro', 'Erro ao processar pagamento. Por favor, tente novamente.', 'error')
    }
  } finally {
    loading.value = false
  }
}

const finishOrder = () => {
  router.push('/')
}

const formatCardNumber = (event) => {
  let value = event.target.value.replace(/\s/g, '')
  let formatted = value.match(/.{1,4}/g)?.join(' ') || value
  paymentData.value.numeroCartao = formatted
}

const formatValidity = (event) => {
  let value = event.target.value.replace(/\D/g, '')
  if (value.length >= 2) {
    value = value.slice(0, 2) + '/' + value.slice(2, 4)
  }
  paymentData.value.validade = value
}

const formatPhone = (event) => {
  let value = event.target.value.replace(/\D/g, '')
  
  if (value.length <= 10) {
    // Formato: (XX) XXXX-XXXX
    if (value.length > 6) {
      value = `(${value.slice(0, 2)}) ${value.slice(2, 6)}-${value.slice(6, 10)}`
    } else if (value.length > 2) {
      value = `(${value.slice(0, 2)}) ${value.slice(2)}`
    } else if (value.length > 0) {
      value = `(${value}`
    }
  } else {
    // Formato: (XX) 9XXXX-XXXX
    value = `(${value.slice(0, 2)}) ${value.slice(2, 7)}-${value.slice(7, 11)}`
  }
  
  formData.value.telefone = value
}

const formatCPF = (event) => {
  let value = event.target.value.replace(/\D/g, '')
  
  if (value.length <= 11) {
    // Formato: XXX.XXX.XXX-XX
    if (value.length > 9) {
      value = `${value.slice(0, 3)}.${value.slice(3, 6)}.${value.slice(6, 9)}-${value.slice(9, 11)}`
    } else if (value.length > 6) {
      value = `${value.slice(0, 3)}.${value.slice(3, 6)}.${value.slice(6)}`
    } else if (value.length > 3) {
      value = `${value.slice(0, 3)}.${value.slice(3)}`
    }
  }
  
  formData.value.cpf = value
}
</script>

<template>
  <main class="checkout-page">
    <Modal 
      :show="showModal"
      :title="modalConfig.title"
      :message="modalConfig.message"
      :type="modalConfig.type"
      :confirmText="modalConfig.confirmText"
      :showCancel="modalConfig.showCancel"
      @close="showModal = false"
    />
    
    <div class="checkout-container">
      <h1>Finalizar Compra</h1>

      <!-- Indicador de etapas -->
      <div class="steps-indicator">
        <div class="step-item" :class="{ active: step >= 1, completed: step > 1 }">
          <div class="step-number">1</div>
          <span>Dados Pessoais</span>
        </div>
        <div class="step-divider"></div>
        <div class="step-item" :class="{ active: step >= 2, completed: step > 2 }">
          <div class="step-number">2</div>
          <span>Pagamento</span>
        </div>
        <div class="step-divider"></div>
        <div class="step-item" :class="{ active: step >= 3 }">
          <div class="step-number">3</div>
          <span>Confirmação</span>
        </div>
      </div>

      <div class="checkout-content">
        <!-- Etapa 1: Dados Pessoais -->
        <div v-if="step === 1" class="checkout-step">
          <div class="form-section">
            <h2><i class="fas fa-user"></i> Dados Pessoais</h2>
            
            <div class="form-group">
              <label>Nome Completo *</label>
              <input 
                type="text" 
                v-model="formData.nome" 
                placeholder="Digite seu nome completo"
                required
              />
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>E-mail *</label>
                <input 
                  type="email" 
                  v-model="formData.email" 
                  placeholder="seu@email.com"
                  required
                />
              </div>

              <div class="form-group">
                <label>Telefone *</label>
                <input 
                  type="tel" 
                  v-model="formData.telefone" 
                  @input="formatPhone"
                  placeholder="(00) 00000-0000"
                  maxlength="15"
                  required
                />
              </div>
            </div>

            <div class="form-group">
              <label>CPF *</label>
              <input 
                type="text" 
                v-model="formData.cpf" 
                @input="formatCPF"
                placeholder="000.000.000-00"
                maxlength="14"
                required
              />
            </div>

            <div class="form-actions">
              <router-link to="/carrinho" class="btn-secondary">
                <i class="fas fa-arrow-left"></i> Voltar ao Carrinho
              </router-link>
              <button class="btn-primary" @click="nextStep">
                Continuar <i class="fas fa-arrow-right"></i>
              </button>
            </div>
          </div>

          <!-- Resumo lateral -->
          <div class="order-summary">
            <h3>Resumo do Pedido</h3>
            
            <div class="summary-items">
              <div v-for="item in cartStore.items" :key="item.id" class="summary-item">
                <img :src="item.image" :alt="item.name" />
                <div class="summary-item-info">
                  <strong>{{ item.name }}</strong>
                  <span>{{ item.quantity }}x {{ formatPrice(item.price) }}</span>
                </div>
                <div class="summary-item-price">
                  {{ formatPrice(item.price * item.quantity) }}
                </div>
              </div>
            </div>

            <div class="summary-divider"></div>

            <div class="summary-row">
              <span>Subtotal:</span>
              <strong>{{ formatPrice(cartStore.totalPrice) }}</strong>
            </div>

            <div class="summary-row total">
              <span>Total:</span>
              <strong>{{ formatPrice(cartStore.totalPrice) }}</strong>
            </div>
          </div>
        </div>

        <!-- Etapa 2: Pagamento -->
        <div v-if="step === 2" class="checkout-step">
          <div class="form-section">
            <h2><i class="fas fa-credit-card"></i> Forma de Pagamento</h2>

            <div class="payment-methods">
              <label class="payment-method" :class="{ active: paymentData.metodo === 'credito' }">
                <input type="radio" v-model="paymentData.metodo" value="credito" />
                <div class="method-content">
                  <i class="fas fa-credit-card"></i>
                  <span>Cartão de Crédito</span>
                </div>
              </label>

              <label class="payment-method" :class="{ active: paymentData.metodo === 'debito' }">
                <input type="radio" v-model="paymentData.metodo" value="debito" />
                <div class="method-content">
                  <i class="fas fa-money-check"></i>
                  <span>Cartão de Débito</span>
                </div>
              </label>

              <label class="payment-method" :class="{ active: paymentData.metodo === 'pix' }">
                <input type="radio" v-model="paymentData.metodo" value="pix" />
                <div class="method-content">
                  <i class="fas fa-qrcode"></i>
                  <span>PIX</span>
                </div>
              </label>

              <label class="payment-method" :class="{ active: paymentData.metodo === 'boleto' }">
                <input type="radio" v-model="paymentData.metodo" value="boleto" />
                <div class="method-content">
                  <i class="fas fa-barcode"></i>
                  <span>Boleto</span>
                </div>
              </label>
            </div>

            <!-- Campos do cartão -->
            <div v-if="paymentData.metodo === 'credito' || paymentData.metodo === 'debito'" class="card-form">
              <div class="form-group">
                <label>Número do Cartão *</label>
                <input 
                  type="text" 
                  v-model="paymentData.numeroCartao"
                  @input="formatCardNumber"
                  placeholder="0000 0000 0000 0000"
                  maxlength="19"
                  required
                />
              </div>

              <div class="form-group">
                <label>Nome no Cartão *</label>
                <input 
                  type="text" 
                  v-model="paymentData.nomeCartao"
                  placeholder="Como está escrito no cartão"
                  required
                />
              </div>

              <div class="form-row">
                <div class="form-group">
                  <label>Validade *</label>
                  <input 
                    type="text" 
                    v-model="paymentData.validade"
                    @input="formatValidity"
                    placeholder="MM/AA"
                    maxlength="5"
                    required
                  />
                </div>

                <div class="form-group">
                  <label>CVV *</label>
                  <input 
                    type="text" 
                    v-model="paymentData.cvv"
                    placeholder="000"
                    maxlength="4"
                    required
                  />
                </div>
              </div>
            </div>

            <!-- Mensagem PIX -->
            <div v-if="paymentData.metodo === 'pix'" class="payment-info">
              <i class="fas fa-info-circle"></i>
              <p>Após confirmar o pedido, você receberá o código PIX para pagamento.</p>
            </div>

            <!-- Mensagem Boleto -->
            <div v-if="paymentData.metodo === 'boleto'" class="payment-info">
              <i class="fas fa-info-circle"></i>
              <p>O boleto será gerado após a confirmação do pedido e enviado para seu e-mail.</p>
            </div>

            <div class="form-actions">
              <button class="btn-secondary" @click="previousStep">
                <i class="fas fa-arrow-left"></i> Voltar
              </button>
              <button class="btn-primary" @click="processPayment" :disabled="loading">
                {{ loading ? 'Processando...' : 'Finalizar Compra' }} <i class="fas fa-check"></i>
              </button>
            </div>
          </div>

          <!-- Resumo lateral -->
          <div class="order-summary">
            <h3>Resumo do Pedido</h3>
            
            <div class="summary-items">
              <div v-for="item in cartStore.items" :key="item.id" class="summary-item">
                <img :src="item.image" :alt="item.name" />
                <div class="summary-item-info">
                  <strong>{{ item.name }}</strong>
                  <span>{{ item.quantity }}x {{ formatPrice(item.price) }}</span>
                </div>
                <div class="summary-item-price">
                  {{ formatPrice(item.price * item.quantity) }}
                </div>
              </div>
            </div>

            <div class="summary-divider"></div>

            <div class="summary-row total">
              <span>Total:</span>
              <strong>{{ formatPrice(cartStore.totalPrice) }}</strong>
            </div>
          </div>
        </div>

        <!-- Etapa 3: Confirmação -->
        <div v-if="step === 3" class="checkout-step confirmation">
          <div class="success-message">
            <div class="success-icon">
              <i class="fas fa-check-circle"></i>
            </div>
            <h2>Pedido Realizado com Sucesso!</h2>
            <p class="order-number">Número do pedido: <strong>#{{ orderId }}</strong></p>
            
            <div class="confirmation-info">
              <div v-if="paymentData.metodo === 'pix'" class="payment-instructions">
                <i class="fas fa-qrcode"></i>
                <h3>Pagamento via PIX</h3>
                <p>Um código PIX foi enviado para seu e-mail.</p>
                <p>O pedido será processado após a confirmação do pagamento.</p>
              </div>

              <div v-if="paymentData.metodo === 'boleto'" class="payment-instructions">
                <i class="fas fa-barcode"></i>
                <h3>Pagamento via Boleto</h3>
                <p>O boleto foi enviado para seu e-mail.</p>
                <p>O pedido será processado após a confirmação do pagamento.</p>
              </div>

              <div v-if="paymentData.metodo === 'credito' || paymentData.metodo === 'debito'" class="payment-instructions">
                <i class="fas fa-credit-card"></i>
                <h3>Pagamento Aprovado</h3>
                <p>Seu pedido está sendo processado!</p>
                <p>Você receberá um e-mail com os detalhes em breve.</p>
              </div>
            </div>

            <div class="customer-info">
              <h3>Dados do Cliente</h3>
              <p><strong>Nome:</strong> {{ formData.nome }}</p>
              <p><strong>E-mail:</strong> {{ formData.email }}</p>
              <p><strong>Total Pago:</strong> {{ formatPrice(orderTotal) }}</p>
            </div>

            <button class="btn-primary" @click="finishOrder">
              <i class="fas fa-home"></i> Voltar para a Loja
            </button>
          </div>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.checkout-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 100px 20px 80px;
}

.checkout-container {
  max-width: 1200px;
  margin: 0 auto;
}

.checkout-container h1 {
  text-align: center;
  font-size: 2.5rem;
  margin-bottom: 3rem;
  color: #333;
  font-weight: 700;
}

/* Indicador de etapas */
.steps-indicator {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-bottom: 3rem;
  gap: 0;
}

.step-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
}

.step-number {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: #e5e7eb;
  color: #6b7280;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1.2rem;
  transition: all 0.3s ease;
}

.step-item.active .step-number {
  background: #7c3aed;
  color: white;
}

.step-item.completed .step-number {
  background: #10b981;
  color: white;
}

.step-item span {
  font-size: 0.9rem;
  color: #6b7280;
  font-weight: 600;
}

.step-item.active span {
  color: #7c3aed;
}

.step-divider {
  width: 100px;
  height: 2px;
  background: #e5e7eb;
  margin: 0 1rem;
  margin-bottom: 1.5rem;
}

/* Conteúdo do checkout */
.checkout-content {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
}

.checkout-step {
  display: grid;
  grid-template-columns: 1fr 400px;
  gap: 2rem;
}

.form-section {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.form-section h2 {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 1.8rem;
  margin-bottom: 2rem;
  color: #333;
  font-weight: 600;
}

.form-section h2 i {
  color: #7c3aed;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #374151;
  font-weight: 600;
  font-size: 0.95rem;
}

.form-group input {
  width: 100%;
  padding: 0.9rem;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.2s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #7c3aed;
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

/* Métodos de pagamento */
.payment-methods {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
  margin-bottom: 2rem;
}

.payment-method {
  cursor: pointer;
}

.payment-method input[type="radio"] {
  display: none;
}

.method-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.75rem;
  padding: 1.5rem;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
  transition: all 0.2s ease;
  background: white;
}

.method-content i {
  font-size: 2rem;
  color: #6b7280;
}

.method-content span {
  font-weight: 600;
  color: #374151;
}

.payment-method.active .method-content {
  border-color: #7c3aed;
  background: #f5f3ff;
}

.payment-method.active .method-content i,
.payment-method.active .method-content span {
  color: #7c3aed;
}

.payment-info {
  display: flex;
  gap: 1rem;
  padding: 1.5rem;
  background: #eff6ff;
  border-radius: 8px;
  border-left: 4px solid #3b82f6;
  margin-top: 1rem;
}

.payment-info i {
  color: #3b82f6;
  font-size: 1.5rem;
}

.payment-info p {
  color: #1e40af;
  margin: 0;
}

/* Ações do formulário */
.form-actions {
  display: flex;
  gap: 1rem;
  margin-top: 2rem;
}

.btn-primary,
.btn-secondary {
  flex: 1;
  padding: 1rem 2rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  text-decoration: none;
}

.btn-primary {
  background: #7c3aed;
  color: white;
}

.btn-primary:hover:not(:disabled) {
  background: #6d28d9;
  transform: translateY(-2px);
}

.btn-primary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-secondary {
  background: #f3f4f6;
  color: #374151;
}

.btn-secondary:hover {
  background: #e5e7eb;
}

/* Resumo do pedido */
.order-summary {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  height: fit-content;
  position: sticky;
  top: 100px;
}

.order-summary h3 {
  font-size: 1.5rem;
  margin-bottom: 1.5rem;
  color: #333;
  font-weight: 600;
}

.summary-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-height: 400px;
  overflow-y: auto;
  margin-bottom: 1.5rem;
}

.summary-item {
  display: flex;
  gap: 1rem;
  align-items: flex-start;
}

.summary-item img {
  width: 60px;
  height: 45px;
  object-fit: contain;
  border-radius: 6px;
  background: #f9fafb;
  padding: 0.25rem;
}

.summary-item-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.summary-item-info strong {
  font-size: 0.9rem;
  color: #333;
  font-weight: 600;
}

.summary-item-info span {
  font-size: 0.85rem;
  color: #6b7280;
}

.summary-item-price {
  font-weight: 700;
  color: #7c3aed;
  font-size: 1rem;
}

.summary-divider {
  height: 1px;
  background: #e5e7eb;
  margin: 1.5rem 0;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1rem;
  font-size: 1rem;
  color: #6b7280;
}

.summary-row.total {
  font-size: 1.3rem;
  color: #333;
  margin-top: 1rem;
}

.summary-row.total strong {
  color: #7c3aed;
  font-size: 1.8rem;
}

/* Confirmação */
.checkout-step.confirmation {
  grid-template-columns: 1fr;
}

.success-message {
  background: white;
  padding: 3rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  text-align: center;
  max-width: 700px;
  margin: 0 auto;
}

.success-icon {
  font-size: 5rem;
  color: #10b981;
  margin-bottom: 1.5rem;
}

.success-message h2 {
  font-size: 2rem;
  color: #333;
  margin-bottom: 1rem;
  font-weight: 700;
}

.order-number {
  font-size: 1.1rem;
  color: #6b7280;
  margin-bottom: 2rem;
}

.order-number strong {
  color: #7c3aed;
  font-size: 1.3rem;
}

.confirmation-info {
  margin: 2rem 0;
}

.payment-instructions {
  background: #f9fafb;
  padding: 2rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.payment-instructions i {
  font-size: 3rem;
  color: #7c3aed;
  margin-bottom: 1rem;
}

.payment-instructions h3 {
  font-size: 1.3rem;
  color: #333;
  margin-bottom: 1rem;
  font-weight: 600;
}

.payment-instructions p {
  color: #6b7280;
  margin-bottom: 0.5rem;
}

.customer-info {
  background: #f9fafb;
  padding: 1.5rem;
  border-radius: 8px;
  text-align: left;
  margin-bottom: 2rem;
}

.customer-info h3 {
  font-size: 1.2rem;
  margin-bottom: 1rem;
  color: #333;
  font-weight: 600;
}

.customer-info p {
  margin-bottom: 0.5rem;
  color: #6b7280;
}

.customer-info strong {
  color: #333;
}

/* Responsividade */
@media (max-width: 1024px) {
  .checkout-step {
    grid-template-columns: 1fr;
  }

  .order-summary {
    position: static;
  }
}

@media (max-width: 768px) {
  .steps-indicator {
    flex-direction: column;
    gap: 0.5rem;
  }

  .step-divider {
    width: 2px;
    height: 30px;
    margin: 0;
  }

  .payment-methods {
    grid-template-columns: 1fr;
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .form-actions {
    flex-direction: column;
  }
}
</style>
