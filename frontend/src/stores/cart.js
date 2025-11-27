import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  // Estado
  const items = ref([])

  // Getters
  const itemCount = computed(() => items.value.length)
  
  const totalPrice = computed(() => {
    return items.value.reduce((total, item) => {
      return total + (parseFloat(item.price) * (item.quantity || 1))
    }, 0)
  })

  const totalItems = computed(() => {
    return items.value.reduce((total, item) => {
      return total + (item.quantity || 1)
    }, 0)
  })

  // Actions
  function addItem(product) {
    // Verificar estoque disponível
    if (!product.stock || product.stock <= 0) {
      return { success: false, message: 'Produto esgotado' }
    }

    // Verificar se o item já existe no carrinho
    const existingItem = items.value.find(item => item.id === product.id)
    
    if (existingItem) {
      // Verificar se pode adicionar mais uma unidade
      if (existingItem.quantity >= product.stock) {
        return { success: false, message: 'Estoque insuficiente' }
      }
      existingItem.quantity = (existingItem.quantity || 1) + 1
      saveToLocalStorage()
      return { success: true }
    } else {
      items.value.push({
        ...product,
        quantity: 1,
        addedAt: new Date().toISOString()
      })
      saveToLocalStorage()
      return { success: true }
    }
  }

  function removeItem(productId) {
    const index = items.value.findIndex(item => item.id === productId)
    if (index > -1) {
      items.value.splice(index, 1)
      saveToLocalStorage()
      return true
    }
    return false
  }

  function updateQuantity(productId, quantity) {
    const item = items.value.find(item => item.id === productId)
    if (item) {
      if (quantity <= 0) {
        removeItem(productId)
      } else {
        item.quantity = quantity
        saveToLocalStorage()
      }
      return true
    }
    return false
  }

  function incrementQuantity(productId, maxStock) {
    const item = items.value.find(item => item.id === productId)
    if (item) {
      // Verificar estoque se fornecido
      if (maxStock && item.quantity >= maxStock) {
        return { success: false, message: 'Estoque máximo atingido' }
      }
      item.quantity = (item.quantity || 1) + 1
      saveToLocalStorage()
      return { success: true }
    }
    return { success: false }
  }

  function decrementQuantity(productId) {
    const item = items.value.find(item => item.id === productId)
    if (item) {
      if (item.quantity > 1) {
        item.quantity -= 1
        saveToLocalStorage()
      } else {
        removeItem(productId)
      }
      return true
    }
    return false
  }

  function clearCart() {
    items.value = []
    saveToLocalStorage()
  }

  function isInCart(productId) {
    return items.value.some(item => item.id === productId)
  }

  function getItemQuantity(productId) {
    const item = items.value.find(item => item.id === productId)
    return item ? item.quantity : 0
  }

  // Persistência
  function saveToLocalStorage() {
    localStorage.setItem('cart', JSON.stringify(items.value))
  }

  function loadFromLocalStorage() {
    const saved = localStorage.getItem('cart')
    if (saved) {
      try {
        items.value = JSON.parse(saved)
      } catch (e) {
        console.error('Erro ao carregar carrinho:', e)
        items.value = []
      }
    }
  }

  // Carregar do localStorage ao iniciar
  loadFromLocalStorage()

  return {
    items,
    itemCount,
    totalItems,
    totalPrice,
    addItem,
    removeItem,
    updateQuantity,
    incrementQuantity,
    decrementQuantity,
    clearCart,
    isInCart,
    getItemQuantity
  }
})
