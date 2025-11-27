<script setup>
import { useRouter } from 'vue-router'
import { useCartStore } from '@/stores/cart'
import { computed, ref } from 'vue'
import Modal from '@/components/Modal.vue'

const router = useRouter()
const cartStore = useCartStore()

// Modal
const showModal = ref(false)
const modalConfig = ref({
  title: '',
  message: '',
  type: 'info'
})

const formatPrice = (price) => {
  return parseFloat(price).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

const handleRemoveItem = (productId) => {
  if (confirm('Deseja remover este item do carrinho?')) {
    cartStore.removeItem(productId)
  }
}

const handleClearCart = () => {
  if (confirm('Deseja limpar todo o carrinho?')) {
    cartStore.clearCart()
  }
}

const handleCheckout = () => {
  if (cartStore.items.length === 0) {
    modalConfig.value = {
      title: 'Carrinho Vazio',
      message: 'Seu carrinho está vazio! Adicione produtos antes de finalizar a compra.',
      type: 'warning'
    }
    showModal.value = true
    return
  }
  router.push('/checkout')
}

const incrementQuantity = (item) => {
  const result = cartStore.incrementQuantity(item.id, item.stock)
  if (!result.success) {
    modalConfig.value = {
      title: 'Estoque Insuficiente',
      message: result.message || 'Não foi possível adicionar mais unidades',
      type: 'warning'
    }
    showModal.value = true
  }
}

const decrementQuantity = (productId) => {
  cartStore.decrementQuantity(productId)
}
</script>

<template>
  <main class="cart-page">
    <Modal 
      :show="showModal"
      :title="modalConfig.title"
      :message="modalConfig.message"
      :type="modalConfig.type"
      @close="showModal = false"
    />
    
    <div class="cart-container">
      <h1>Meu Carrinho</h1>

      <!-- Carrinho vazio -->
      <div v-if="cartStore.itemCount === 0" class="empty-cart">
        <div class="empty-icon">🛍️</div>
        <h2>Seu carrinho está vazio</h2>
        <p>Adicione itens incríveis da nossa loja!</p>
        <router-link to="/" class="btn-shop">
          Ir às compras
        </router-link>
      </div>

      <!-- Carrinho com itens -->
      <div v-else class="cart-content">
        <div class="cart-items">
          <div 
            v-for="item in cartStore.items" 
            :key="item.id"
            class="cart-item"
          >
            <div class="item-image">
              <img :src="item.image" :alt="item.name" />
            </div>
            
            <div class="item-info">
              <h3>{{ item.name }}</h3>
              <div class="item-badges">
                <span v-if="item.stattrak" class="badge stattrak">StatTrak™</span>
                <span v-if="item.wear_display" class="badge wear">{{ item.wear_display }}</span>
              </div>
            </div>

            <div class="quantity-controls">
              <button 
                class="qty-btn"
                @click="decrementQuantity(item.id)"
                :disabled="item.quantity <= 1"
              >
                −
              </button>
              <span class="quantity">{{ item.quantity }}</span>
              <button 
                class="qty-btn"
                @click="incrementQuantity(item)"
                :disabled="item.quantity >= item.stock"
                :title="item.quantity >= item.stock ? 'Estoque máximo atingido' : 'Adicionar mais uma unidade'"
              >
                +
              </button>
            </div>

            <div class="item-price">
              {{ formatPrice(item.price * item.quantity) }}
              <span class="unit-price">{{ formatPrice(item.price) }} un.</span>
            </div>

            <button 
              class="btn-remove"
              @click="handleRemoveItem(item.id)"
              title="Remover item"
            >
              ×
            </button>
          </div>
        </div>

        <!-- Resumo do carrinho -->
        <div class="cart-summary">
          <h2>Resumo do Pedido</h2>
          
          <div class="summary-row">
            <span>Total de itens:</span>
            <strong>{{ cartStore.totalItems }}</strong>
          </div>

          <div class="summary-divider"></div>

          <div class="summary-row total">
            <span>Total:</span>
            <strong class="total-price">{{ formatPrice(cartStore.totalPrice) }}</strong>
          </div>

          <button class="btn-checkout" @click="handleCheckout">
            Finalizar Compra
          </button>

          <button class="btn-clear" @click="handleClearCart">
            Limpar Carrinho
          </button>

          <router-link to="/" class="btn-continue">
            ← Continuar Comprando
          </router-link>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.cart-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 100px 20px 80px;
}

.cart-container {
  max-width: 1200px;
  margin: 0 auto;
}

.cart-container h1 {
  text-align: center;
  font-size: 2.5rem;
  margin-bottom: 3rem;
  color: #333;
  font-weight: 600;
}

/* Carrinho vazio */
.empty-cart {
  text-align: center;
  padding: 4rem 2rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.empty-icon {
  font-size: 5rem;
  margin-bottom: 1rem;
}

.empty-cart h2 {
  font-size: 1.8rem;
  margin-bottom: 1rem;
  color: #333;
  font-weight: 600;
}

.empty-cart p {
  font-size: 1.1rem;
  color: #666;
  margin-bottom: 2rem;
}

.btn-shop {
  display: inline-block;
  padding: 1rem 2.5rem;
  background: #7c3aed;
  color: white;
  text-decoration: none;
  border-radius: 8px;
  font-weight: 600;
  transition: all 0.2s ease;
}

.btn-shop:hover {
  background: #6d28d9;
  transform: translateY(-2px);
}

/* Carrinho com itens */
.cart-content {
  display: grid;
  grid-template-columns: 1fr 350px;
  gap: 2rem;
}

.cart-items {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.cart-item {
  display: grid;
  grid-template-columns: 120px 1fr auto auto auto;
  gap: 1.5rem;
  align-items: center;
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: all 0.2s ease;
}

.cart-item:hover {
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.item-image {
  width: 120px;
  height: 80px;
  background: #f9fafb;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.item-image img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.item-info {
  flex: 1;
}

.item-info h3 {
  font-size: 1.1rem;
  color: #333;
  margin-bottom: 0.5rem;
  font-weight: 600;
}

.item-badges {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
}

.badge.stattrak {
  background: #f59e0b;
  color: white;
}

.badge.wear {
  background: #e5e7eb;
  color: #6b7280;
}

.quantity-controls {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: #f9fafb;
  padding: 0.5rem;
  border-radius: 8px;
}

.qty-btn {
  width: 32px;
  height: 32px;
  border: none;
  background: white;
  border-radius: 6px;
  font-size: 1.2rem;
  font-weight: 600;
  color: #7c3aed;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}

.qty-btn:hover:not(:disabled) {
  background: #7c3aed;
  color: white;
}

.qty-btn:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

.quantity {
  min-width: 30px;
  text-align: center;
  font-weight: 600;
  color: #333;
}

.item-price {
  text-align: right;
}

.item-price {
  font-size: 1.3rem;
  font-weight: 700;
  color: #7c3aed;
}

.unit-price {
  display: block;
  font-size: 0.8rem;
  color: #9ca3af;
  font-weight: 400;
  margin-top: 0.25rem;
}

.btn-remove {
  background: #fee;
  border: none;
  border-radius: 8px;
  width: 40px;
  height: 40px;
  font-size: 1.5rem;
  color: #ef4444;
  cursor: pointer;
  transition: all 0.2s ease;
  font-weight: 300;
}

.btn-remove:hover {
  background: #ef4444;
  color: white;
}

/* Resumo do carrinho */
.cart-summary {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  height: fit-content;
  position: sticky;
  top: 100px;
}

.cart-summary h2 {
  font-size: 1.5rem;
  margin-bottom: 1.5rem;
  color: #333;
  font-weight: 600;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1rem;
  color: #666;
  font-size: 1rem;
}

.summary-row.total {
  font-size: 1.3rem;
  margin-top: 1rem;
  color: #333;
}

.total-price {
  color: #7c3aed;
  font-size: 1.8rem;
  font-weight: 700;
}

.summary-divider {
  height: 1px;
  background: #e5e7eb;
  margin: 1.5rem 0;
}

.btn-checkout,
.btn-clear,
.btn-continue {
  width: 100%;
  padding: 1rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-top: 1rem;
  font-size: 1rem;
  display: block;
  text-align: center;
  text-decoration: none;
}

.btn-checkout {
  background: #10b981;
  color: white;
}

.btn-checkout:hover {
  background: #059669;
  transform: translateY(-2px);
}

.btn-clear {
  background: #fee;
  color: #ef4444;
}

.btn-clear:hover {
  background: #ef4444;
  color: white;
}

.btn-continue {
  background: #f9fafb;
  color: #7c3aed;
  border: 1px solid #e5e7eb;
}

.btn-continue:hover {
  background: #f3f4f6;
}

/* Responsividade */
@media (max-width: 1024px) {
  .cart-content {
    grid-template-columns: 1fr;
  }

  .cart-summary {
    position: static;
  }
}

@media (max-width: 768px) {
  .cart-item {
    grid-template-columns: 1fr;
    text-align: center;
    gap: 1rem;
  }

  .item-image {
    margin: 0 auto;
  }

  .item-badges {
    justify-content: center;
  }

  .quantity-controls {
    justify-content: center;
  }

  .item-price {
    text-align: center;
  }

  .btn-remove {
    margin: 0 auto;
  }

  .cart-container h1 {
    font-size: 2rem;
  }
}
</style>
