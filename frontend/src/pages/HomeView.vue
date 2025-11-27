<script setup>
import { ref, computed } from 'vue'
import axios from '@/Plugins/axios'
import { useCartStore } from '@/stores/cart'
import Modal from '@/components/Modal.vue'

const cartStore = useCartStore()
const skins = ref([])
const imageLoaded = ref({})
const searchQuery = ref('')
const selectedSort = ref('price-asc')
const selectedWeapon = ref('')
const selectedWear = ref('')

// Modal
const showModal = ref(false)
const modalConfig = ref({
  title: '',
  message: '',
  type: 'info'
})

// Listas únicas de armas e desgastes
const weapons = ref([])
const wears = ref([])

axios.get('/produtos')
  .then(response => {
    console.log('Produtos carregados:', response.data)
    // A API retorna campos como weapon_name, skin_name, wear_display, stattrak
    skins.value = response.data.map(produto => ({
      id: produto.id,
      weapon_name: produto.weapon_name,
      skin_name: produto.skin_name,
      stattrak: produto.stattrak,
      wear: produto.wear,
      wear_display: produto.wear_display,
      image: produto.image || '',
      price: produto.price,
      stock: produto.stock,
      // Nome composto para exibição
      name: `${produto.stattrak ? 'StatTrak™ ' : ''}${produto.weapon_name || ''} | ${produto.skin_name || ''}${produto.wear_display ? ' (' + produto.wear_display + ')' : ''}`.trim()
    }))
    
    // Extrair armas e desgastes únicos
    weapons.value = [...new Set(skins.value.map(s => s.weapon_name).filter(Boolean))].sort()
    wears.value = [...new Set(skins.value.map(s => s.wear_display || s.wear).filter(Boolean))].sort()
  })
  .catch(error => {
    console.error('Erro ao carregar produtos:', error)
  })

const formatPrice = (price) => {
  return parseFloat(price).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

const buySkin = (product) => {
  const result = cartStore.addItem(product)
  if (!result.success) {
    modalConfig.value = {
      title: 'Não foi possível adicionar',
      message: result.message || 'Erro ao adicionar ao carrinho',
      type: 'warning'
    }
    showModal.value = true
  }
}

const getProductName = (product) => {
  return product.weapon_name && product.skin_name
    ? `${product.stattrak ? 'StatTrak™ ' : ''}${product.weapon_name} | ${product.skin_name} (${product.wear_display || product.wear})`
    : 'Produto sem nome'
}
const onImageLoad = (productId) => {
  imageLoaded.value[productId] = true
}

const onImageError = (event, productId) => {
  console.error(`Erro ao carregar imagem do produto ${productId}`)
  imageLoaded.value[productId] = true // Marca como "carregada" para parar o skeleton
  event.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23333" width="200" height="200"/%3E%3Ctext fill="%23666" font-family="sans-serif" font-size="14" x="50%25" y="50%25" text-anchor="middle" dy=".3em"%3ESem imagem%3C/text%3E%3C/svg%3E'
}

// Filtros e busca
const filteredAndSortedSkins = computed(() => {
  let result = [...skins.value]
  
  // Filtro por busca
  if (searchQuery.value) {
    result = result.filter(skin => 
      skin.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      skin.weapon_name?.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      skin.skin_name?.toLowerCase().includes(searchQuery.value.toLowerCase())
    )
  }
  
  // Filtro por arma
  if (selectedWeapon.value) {
    result = result.filter(skin => skin.weapon_name === selectedWeapon.value)
  }
  
  // Filtro por desgaste
  if (selectedWear.value) {
    result = result.filter(skin => 
      (skin.wear_display || skin.wear) === selectedWear.value
    )
  }
  
  // Ordenação
  switch (selectedSort.value) {
    case 'price-asc':
      result.sort((a, b) => parseFloat(a.price) - parseFloat(b.price))
      break
    case 'price-desc':
      result.sort((a, b) => parseFloat(b.price) - parseFloat(a.price))
      break
    case 'rarity-stattrak':
      result.sort((a, b) => {
        if (a.stattrak === b.stattrak) return 0
        return a.stattrak ? -1 : 1
      })
      break
    case 'name':
      result.sort((a, b) => a.name.localeCompare(b.name))
      break
  }
  
  return result
})

// Limpar filtros
const clearFilters = () => {
  searchQuery.value = ''
  selectedWeapon.value = ''
  selectedWear.value = ''
  selectedSort.value = 'price-asc'
}
</script>

<template>
  <main>
    <Modal 
      :show="showModal"
      :title="modalConfig.title"
      :message="modalConfig.message"
      :type="modalConfig.type"
      @close="showModal = false"
    />
    
    <section class="section_skins">
      <div class="skins-container">
        <h2>Nossas Skins</h2>
        
        <!-- Filtros -->
        <div class="filters-section">
          <div class="filters-grid">
            <div class="filter-group">
              <label><i class="fas fa-search"></i> Buscar</label>
              <input 
                type="text" 
                v-model="searchQuery" 
                placeholder="Nome da skin ou arma..."
                class="filter-input"
              />
            </div>
            
            <div class="filter-group">
              <label><i class="fas fa-gun"></i> Arma</label>
              <select v-model="selectedWeapon" class="filter-select">
                <option value="">Todas as Armas</option>
                <option v-for="weapon in weapons" :key="weapon" :value="weapon">
                  {{ weapon }}
                </option>
              </select>
            </div>
            
            <div class="filter-group">
              <label><i class="fas fa-shield-alt"></i> Desgaste</label>
              <select v-model="selectedWear" class="filter-select">
                <option value="">Todos os Desgastes</option>
                <option v-for="wear in wears" :key="wear" :value="wear">
                  {{ wear }}
                </option>
              </select>
            </div>
            
            <div class="filter-group">
              <label><i class="fas fa-sort"></i> Ordenar</label>
              <select v-model="selectedSort" class="filter-select">
                <option value="price-asc">Preço: Menor para Maior</option>
                <option value="price-desc">Preço: Maior para Menor</option>
                <option value="rarity-stattrak">Raridade (StatTrak™)</option>
                <option value="name">Nome (A-Z)</option>
              </select>
            </div>
          </div>
          
          <div class="filter-actions">
            <button @click="clearFilters" class="btn-clear-filters">
              <i class="fas fa-times"></i> Limpar Filtros
            </button>
            <span class="results-count">
              {{ filteredAndSortedSkins.length }} {{ filteredAndSortedSkins.length === 1 ? 'produto' : 'produtos' }}
            </span>
          </div>
        </div>

        <div class="skins-grid" v-if="filteredAndSortedSkins.length > 0">
          <div
            v-for="skin in filteredAndSortedSkins"
            :key="skin.id"
            class="skin-card"
          >
            <div class="image-container">
              <div v-if="!imageLoaded[skin.id]" class="skeleton-loader"></div>
              <img
                :src="skin.image"
                :alt="skin.name"
                :class="{'image-loaded': imageLoaded[skin.id]}"
                @load="onImageLoad(skin.id)"
                @error="onImageError($event, skin.id)"
              />
            </div>

            <h3>{{ skin.name }}</h3>

            <div class="badges">
              <span v-if="skin.stattrak" class="badge statrak">StatTrak™</span>
              <span v-if="skin.wear_display || skin.wear" class="badge wear">{{ skin.wear_display || skin.wear }}</span>
            </div>

            <p class="price">{{ formatPrice(skin.price) }}</p>
            <button 
              v-if="skin.stock > 0 && !cartStore.isInCart(skin.id)"
              class="btn-buy" 
              @click="buySkin(skin)"
            >
              🛒 Adicionar
            </button>
            <button 
              v-else-if="cartStore.isInCart(skin.id)"
              class="btn-in-cart" 
              disabled
            >
              ✅ No Carrinho
            </button>
            <button 
              v-else
              class="btn-sold-out" 
              disabled
            >
              ❌ Esgotado
            </button>
          </div>
        </div>
        
        <div v-else class="empty-state">
          <i class="fas fa-search" style="font-size: 3rem; color: #ccc; margin-bottom: 1rem;"></i>
          <p>Nenhum produto encontrado com os filtros selecionados.</p>
          <button @click="clearFilters" class="btn">Limpar Filtros</button>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
main {
  margin: 0;
  padding: 0;
  background: #f5f5f5;
}

/* SECTION SKINS */
.section_skins {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 100px 20px 80px;
}

.skins-container {
  max-width: 1400px;
  margin: 0 auto;
}

.skins-container h2 {
  text-align: center;
  font-size: 2.5rem;
  margin-bottom: 2rem;
  color: #1a1a1a;
  font-weight: 700;
  letter-spacing: -1px;
}

/* FILTROS */
.filters-section {
  background: white;
  border-radius: 12px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.filters-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 1.5rem;
}

.filter-group {
  display: flex;
  flex-direction: column;
}

.filter-group label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 600;
  color: #374151;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.filter-group label i {
  color: #7c3aed;
  font-size: 0.9rem;
}

.filter-input,
.filter-select {
  padding: 0.8rem;
  border: 1px solid #e5e7eb;
  border-radius: 8px;
  font-size: 0.95rem;
  background: white;
  color: #333;
  transition: all 0.2s ease;
}

.filter-input:focus,
.filter-select:focus {
  outline: none;
  border-color: #7c3aed;
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1);
}

.filter-input::placeholder {
  color: #9ca3af;
}

.filter-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 1rem;
  border-top: 1px solid #f3f4f6;
}

.btn-clear-filters {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.7rem 1.5rem;
  background: #f3f4f6;
  color: #6b7280;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 0.9rem;
}

.btn-clear-filters:hover {
  background: #e5e7eb;
  color: #374151;
}

.results-count {
  color: #6b7280;
  font-weight: 600;
  font-size: 0.95rem;
}

/* GRID SKINS */
.skins-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
}

.skin-card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  transition: all 0.2s ease;
  text-align: center;
  border: 1px solid #e5e5e5;
}

.skin-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

/* Image Container */
.image-container {
  position: relative;
  width: 100%;
  height: 200px;
  border-radius: 8px;
  margin-bottom: 1rem;
  background-color: #f8f8f8;
  overflow: hidden;
}

.skeleton-loader {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    #f0f0f0 0%,
    #e0e0e0 50%,
    #f0f0f0 100%
  );
  background-size: 200% 100%;
  animation: loading 1.5s infinite;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}

.image-container img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: contain;
  border-radius: 8px;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.image-container img.image-loaded {
  opacity: 1;
}

.skin-card h3 {
  font-size: 1rem;
  margin-bottom: 0.8rem;
  color: #1a1a1a;
  min-height: 2.5em;
  font-weight: 600;
  line-height: 1.4;
}

.badges {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
  margin-bottom: 1rem;
  flex-wrap: wrap;
}

.badge {
  padding: 0.3em 0.7em;
  border-radius: 6px;
  font-size: 0.75rem;
  font-weight: 600;
}

.badge.stattrak {
  background: #ff6b00;
  color: white;
}

.badge.wear {
  background: #e5e5e5;
  color: #666;
}

.skin-card .price {
  font-size: 1.5rem;
  color: #1a1a1a;
  font-weight: 700;
  margin: 1rem 0 0.8rem 0;
}

/* BOTÃO COMPRAR */
.btn-buy {
  width: 100%;
  padding: 0.8em;
  font-size: 0.95rem;
  color: white;
  background: #667eea;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s ease;
}

.btn-buy:hover:not(:disabled) {
  background: #5568d3;
  transform: translateY(-1px);
}

.btn-buy:active {
  transform: translateY(0);
}

.btn-buy:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.btn-in-cart {
  width: 100%;
  padding: 0.8em;
  font-size: 0.95rem;
  color: white;
  background: #10b981;
  border: none;
  border-radius: 8px;
  cursor: not-allowed;
  font-weight: 600;
  opacity: 0.8;
}

.btn-sold-out {
  width: 100%;
  padding: 0.8em;
  font-size: 0.95rem;
  color: white;
  background: #6b7280;
  border: none;
  border-radius: 8px;
  cursor: not-allowed;
  font-weight: 600;
  opacity: 0.7;
}

.loading, .error, .empty-state {
  text-align: center;
  padding: 3rem;
  font-size: 1.2rem;
}

.error {
  color: #ef4444;
}

.empty-state {
  background: white;
  border-radius: 12px;
  padding: 4rem 2rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
}

.empty-state p {
  color: #6b7280;
  margin-bottom: 1rem;
}

.btn {
  padding: 0.8rem 2rem;
  font-size: 1rem;
  color: white;
  background: #7c3aed;
  font-weight: 600;
  cursor: pointer;
  border: none;
  border-radius: 8px;
  transition: all 0.2s ease;
}

.btn:hover {
  background: #6d28d9;
  transform: translateY(-2px);
}

/* Responsividade */
@media (max-width: 768px) {
  .skins-container h2 {
    font-size: 2rem;
  }
  
  .filters-section {
    padding: 1.5rem;
  }
  
  .filters-grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }
  
  .filter-actions {
    flex-direction: column;
    gap: 1rem;
    align-items: stretch;
  }
  
  .btn-clear-filters {
    justify-content: center;
  }
  
  .results-count {
    text-align: center;
  }
  
  .skins-grid {
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
    gap: 1.5rem;
  }
}
</style>
