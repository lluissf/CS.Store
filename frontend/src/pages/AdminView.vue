<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import axios from '@/Plugins/axios'
import Modal from '@/components/Modal.vue'

const router = useRouter()
const authStore = useAuthStore()

const products = ref([])
const loading = ref(false)
const error = ref('')

// Modal de notificação
const showModal = ref(false)
const modalConfig = ref({
  title: '',
  message: '',
  type: 'info'
})

// Modal de edição
const showEditModal = ref(false)
const editingProduct = ref(null)
const weapons = ref([])
const skins = ref([])

// Modal de delete
const showDeleteModal = ref(false)
const deletingProduct = ref(null)

// Modal de adicionar
const showAddModal = ref(false)

// Form de edição
const editForm = ref({
  weapon: '',
  skin: '',
  wear: '',
  float_value: '',
  stattrak: false,
  price: '',
  stock: '',
  description: '',
  image: null
})

const imagePreview = ref('')

// Form de adicionar
const addForm = ref({
  weapon: '',
  skin: '',
  wear: 'FN',
  float_value: '',
  stattrak: false,
  price: '',
  stock: 1,
  description: '',
  image: null
})

const addImagePreview = ref('')

// Abas de gerenciamento
const activeTab = ref('products') // 'products', 'weapons', 'skins'

// Modals de Arma
const showWeaponModal = ref(false)
const weaponForm = ref({
  name: '',
  category: ''
})
const categories = ref([])

// Modals de Skin
const showSkinModal = ref(false)
const skinForm = ref({
  name: '',
  rarity: '',
  collection: ''
})

const rarityOptions = [
  'Consumer Grade',
  'Industrial Grade',
  'Mil-Spec',
  'Restricted',
  'Classified',
  'Covert',
  'Contraband'
]

const wearOptions = [
  { value: 'FN', label: 'Factory New' },
  { value: 'MW', label: 'Minimal Wear' },
  { value: 'FT', label: 'Field-Tested' },
  { value: 'WW', label: 'Well-Worn' },
  { value: 'BS', label: 'Battle-Scarred' }
]

// Carregar produtos
const loadProducts = async () => {
  loading.value = true
  error.value = ''
  try {
    const response = await axios.get('/produtos')
    products.value = response.data.map(produto => ({
      ...produto,
      image: produto.image || ''
    }))
  } catch (err) {
    console.error('Erro ao carregar produtos:', err)
    error.value = 'Erro ao carregar produtos'
  } finally {
    loading.value = false
  }
}

// Carregar armas e skins para o formulário
const loadFormData = async () => {
  try {
    const [weaponsRes, skinsRes, categoriesRes] = await Promise.all([
      axios.get('/armas'),
      axios.get('/skins'),
      axios.get('/categorias')
    ])
    weapons.value = weaponsRes.data
    skins.value = skinsRes.data
    categories.value = categoriesRes.data
  } catch (err) {
    console.error('Erro ao carregar dados do formulário:', err)
  }
}

// Abrir modal de edição
const openEditModal = (product) => {
  editingProduct.value = product
  editForm.value = {
    weapon: product.weapon,
    skin: product.skin,
    wear: product.wear,
    float_value: product.float_value || '',
    stattrak: product.stattrak,
    price: product.price,
    stock: product.stock,
    description: product.description || '',
    image: null
  }
  imagePreview.value = product.image
  showEditModal.value = true
}

// Fechar modal
const closeEditModal = () => {
  showEditModal.value = false
  editingProduct.value = null
  editForm.value = {
    weapon: '',
    skin: '',
    wear: '',
    float_value: '',
    stattrak: false,
    price: '',
    stock: '',
    description: '',
    image: null
  }
  imagePreview.value = ''
}

// Abrir modal de adicionar
const openAddModal = () => {
  addForm.value = {
    weapon: '',
    skin: '',
    wear: 'FN',
    float_value: '',
    stattrak: false,
    price: '',
    stock: 1,
    description: '',
    image: null
  }
  addImagePreview.value = ''
  showAddModal.value = true
}

// Fechar modal de adicionar
const closeAddModal = () => {
  showAddModal.value = false
  addForm.value = {
    weapon: '',
    skin: '',
    wear: 'FN',
    stattrak: false,
    price: '',
    stock: 1,
    description: '',
    image: null
  }
  addImagePreview.value = ''
}

// Manipular mudança de arquivo
const handleFileChange = (event) => {
  const file = event.target.files[0]
  if (file) {
    editForm.value.image = file
    const reader = new FileReader()
    reader.onload = (e) => {
      imagePreview.value = e.target.result
    }
    reader.readAsDataURL(file)
  }
}

// Manipular mudança de arquivo para adicionar
const handleAddFileChange = (event) => {
  const file = event.target.files[0]
  if (file) {
    addForm.value.image = file
    const reader = new FileReader()
    reader.onload = (e) => {
      addImagePreview.value = e.target.result
    }
    reader.readAsDataURL(file)
  }
}

// Salvar edições
const saveProduct = async () => {
  if (!editingProduct.value) return
  
  loading.value = true
  try {
    const formData = new FormData()
    formData.append('weapon', editForm.value.weapon)
    formData.append('skin', editForm.value.skin)
    formData.append('wear', editForm.value.wear)
    if (editForm.value.float_value) {
      formData.append('float_value', editForm.value.float_value)
    }
    formData.append('stattrak', editForm.value.stattrak)
    formData.append('price', editForm.value.price)
    formData.append('stock', editForm.value.stock)
    formData.append('description', editForm.value.description)
    
    if (editForm.value.image) {
      formData.append('image', editForm.value.image)
    }
    
    await axios.put(`/produtos/${editingProduct.value.id}/`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Produto atualizado com sucesso!',
      type: 'success'
    }
    showModal.value = true
    closeEditModal()
    loadProducts()
  } catch (err) {
    console.error('Erro ao salvar produto:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao atualizar produto',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

// Adicionar novo produto
const addProduct = async () => {
  if (!addForm.value.weapon || !addForm.value.skin || !addForm.value.image) {
    modalConfig.value = {
      title: 'Campos Obrigatórios',
      message: 'Por favor, preencha todos os campos obrigatórios',
      type: 'warning'
    }
    showModal.value = true
    return
  }
  
  loading.value = true
  try {
    const formData = new FormData()
    formData.append('weapon', addForm.value.weapon)
    formData.append('skin', addForm.value.skin)
    formData.append('wear', addForm.value.wear)
    if (addForm.value.float_value) {
      formData.append('float_value', addForm.value.float_value)
    }
    formData.append('stattrak', addForm.value.stattrak)
    formData.append('price', addForm.value.price)
    formData.append('stock', addForm.value.stock)
    formData.append('description', addForm.value.description)
    formData.append('image', addForm.value.image)
    
    await axios.post('/produtos/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Produto adicionado com sucesso!',
      type: 'success'
    }
    showModal.value = true
    closeAddModal()
    loadProducts()
  } catch (err) {
    console.error('Erro ao adicionar produto:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao adicionar produto',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

// Abrir modal de delete
const openDeleteModal = (product) => {
  deletingProduct.value = product
  showDeleteModal.value = true
}

// Fechar modal de delete
const closeDeleteModal = () => {
  showDeleteModal.value = false
  deletingProduct.value = null
}

// Deletar produto
const confirmDelete = async () => {
  if (!deletingProduct.value) return
  
  loading.value = true
  try {
    await axios.delete(`/produtos/${deletingProduct.value.id}/`)
    closeDeleteModal()
    loadProducts()
  } catch (err) {
    console.error('Erro ao deletar produto:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao deletar produto',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

const formatPrice = (price) => {
  return parseFloat(price).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

const getProductName = (product) => {
  return product.weapon_name && product.skin_name
    ? `${product.stattrak ? 'StatTrak™ ' : ''}${product.weapon_name} | ${product.skin_name} (${product.wear_display || product.wear})`
    : 'Produto sem nome'
}

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}

// Funções de Arma
const openWeaponModal = () => {
  weaponForm.value = { name: '', category: '' }
  showWeaponModal.value = true
}

const closeWeaponModal = () => {
  showWeaponModal.value = false
  weaponForm.value = { name: '', category: '' }
}

const saveWeapon = async () => {
  if (!weaponForm.value.name || !weaponForm.value.category) {
    modalConfig.value = {
      title: 'Campos Obrigatórios',
      message: 'Preencha todos os campos',
      type: 'warning'
    }
    showModal.value = true
    return
  }
  
  loading.value = true
  try {
    await axios.post('/armas/', {
      name: weaponForm.value.name,
      category: weaponForm.value.category,
      damage: 0,
      fire_rate: 0,
      magazine_size: 0
    })
    
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Arma cadastrada com sucesso!',
      type: 'success'
    }
    showModal.value = true
    closeWeaponModal()
    loadFormData()
  } catch (err) {
    console.error('Erro ao cadastrar arma:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao cadastrar arma',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

const deleteWeapon = async (weaponId) => {
  if (!confirm('Tem certeza que deseja deletar esta arma?')) return
  
  loading.value = true
  try {
    await axios.delete(`/armas/${weaponId}/`)
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Arma deletada com sucesso!',
      type: 'success'
    }
    showModal.value = true
    loadFormData()
  } catch (err) {
    console.error('Erro ao deletar arma:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao deletar arma. Pode haver produtos usando esta arma.',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

// Funções de Skin
const openSkinModal = () => {
  skinForm.value = { name: '', rarity: '', collection: '' }
  showSkinModal.value = true
}

const closeSkinModal = () => {
  showSkinModal.value = false
  skinForm.value = { name: '', rarity: '', collection: '' }
}

const saveSkin = async () => {
  if (!skinForm.value.name || !skinForm.value.rarity) {
    modalConfig.value = {
      title: 'Campos Obrigatórios',
      message: 'Preencha nome e raridade',
      type: 'warning'
    }
    showModal.value = true
    return
  }
  
  loading.value = true
  try {
    await axios.post('/skins/', skinForm.value)
    
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Skin cadastrada com sucesso!',
      type: 'success'
    }
    showModal.value = true
    closeSkinModal()
    loadFormData()
  } catch (err) {
    console.error('Erro ao cadastrar skin:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao cadastrar skin',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

const deleteSkin = async (skinId) => {
  if (!confirm('Tem certeza que deseja deletar esta skin?')) return
  
  loading.value = true
  try {
    await axios.delete(`/skins/${skinId}/`)
    modalConfig.value = {
      title: 'Sucesso',
      message: 'Skin deletada com sucesso!',
      type: 'success'
    }
    showModal.value = true
    loadFormData()
  } catch (err) {
    console.error('Erro ao deletar skin:', err)
    modalConfig.value = {
      title: 'Erro',
      message: 'Erro ao deletar skin. Pode haver produtos usando esta skin.',
      type: 'error'
    }
    showModal.value = true
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadProducts()
  loadFormData()
})
</script>

<template>
  <main class="admin-page">
    <Modal 
      :show="showModal"
      :title="modalConfig.title"
      :message="modalConfig.message"
      :type="modalConfig.type"
      @close="showModal = false"
    />
    
    <div class="admin-container">
      <div class="admin-header">
        <h1>⚙️ Painel de Administração</h1>
        <div class="admin-actions">
          <span class="admin-user">
            <i class="fas fa-user-shield"></i>
            {{ authStore.user?.username }}
          </span>
          <button class="btn-logout" @click="handleLogout" title="Sair">
            <i class="fas fa-sign-out-alt"></i>
            Sair
          </button>
        </div>
      </div>

      <!-- Tabs de navegação -->
      <div class="tabs-container">
        <button 
          :class="['tab', { active: activeTab === 'products' }]"
          @click="activeTab = 'products'"
        >
          <i class="fas fa-box"></i> Produtos
        </button>
        <button 
          :class="['tab', { active: activeTab === 'weapons' }]"
          @click="activeTab = 'weapons'"
        >
          <i class="fas fa-crosshairs"></i> Armas
        </button>
        <button 
          :class="['tab', { active: activeTab === 'skins' }]"
          @click="activeTab = 'skins'"
        >
          <i class="fas fa-palette"></i> Skins
        </button>
      </div>

      <!-- Conteúdo da aba Produtos -->
      <div v-if="activeTab === 'products'" class="tab-content">
        <div class="section-header">
          <h2>Gerenciar Produtos</h2>
          <button class="btn-add" @click="openAddModal">
            <i class="fas fa-plus"></i>
            Adicionar Produto
          </button>
        </div>

      <div v-if="loading && products.length === 0" class="loading">
        Carregando produtos...
      </div>

      <div v-else-if="error" class="error">
        {{ error }}
      </div>

      <div v-else class="products-table">
        <div class="table-header">
          <span class="col-image">Imagem</span>
          <span class="col-name">Nome</span>
          <span class="col-price">Preço</span>
          <span class="col-stock">Estoque</span>
          <span class="col-actions">Ações</span>
        </div>

        <div 
          v-for="product in products" 
          :key="product.id"
          class="table-row"
        >
          <div class="col-image">
            <img 
              :src="product.image || '/placeholder.png'" 
              :alt="product.weapon_name"
              @error="(e) => console.log('Erro ao carregar imagem:', product.image, e)"
            />
          </div>
          <div class="col-name">
            <strong>{{ getProductName(product) }}</strong>
          </div>
          <div class="col-price">
            {{ formatPrice(product.price) }}
          </div>
          <div class="col-stock">
            {{ product.stock }} un.
          </div>
          <div class="col-actions">
            <button 
              class="btn-edit"
              @click="openEditModal(product)"
              title="Editar"
            >
              ✏️
            </button>
            <button 
              class="btn-delete"
              @click="openDeleteModal(product)"
              title="Deletar"
            >
              🗑️
            </button>
          </div>
        </div>
      </div>
      </div>

      <!-- Conteúdo da aba Armas -->
      <div v-if="activeTab === 'weapons'" class="tab-content">
        <div class="section-header">
          <h2>Gerenciar Armas</h2>
          <button class="btn-add" @click="openWeaponModal">
            <i class="fas fa-plus"></i>
            Cadastrar Arma
          </button>
        </div>

        <div class="items-grid">
          <div v-for="weapon in weapons" :key="weapon.id" class="item-card">
            <div class="item-info">
              <h3>{{ weapon.name }}</h3>
              <p class="item-category">{{ weapon.category_name }}</p>
            </div>
            <button class="btn-delete-small" @click="deleteWeapon(weapon.id)" title="Deletar">
              <i class="fas fa-trash"></i>
            </button>
          </div>
        </div>
      </div>

      <!-- Conteúdo da aba Skins -->
      <div v-if="activeTab === 'skins'" class="tab-content">
        <div class="section-header">
          <h2>Gerenciar Skins</h2>
          <button class="btn-add" @click="openSkinModal">
            <i class="fas fa-plus"></i>
            Cadastrar Skin
          </button>
        </div>

        <div class="items-grid">
          <div v-for="skin in skins" :key="skin.id" class="item-card">
            <div class="item-info">
              <h3>{{ skin.name }}</h3>
              <p class="item-rarity">{{ skin.rarity }}</p>
              <p class="item-collection" v-if="skin.collection">{{ skin.collection }}</p>
            </div>
            <button class="btn-delete-small" @click="deleteSkin(skin.id)" title="Deletar">
              <i class="fas fa-trash"></i>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal de Edição de Produto -->
    <div v-if="showEditModal" class="modal-overlay" @click="closeEditModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2>✏️ Editar Produto</h2>
          <button class="btn-close" @click="closeEditModal">✕</button>
        </div>

        <form @submit.prevent="saveProduct" class="edit-form">
          <div class="form-row">
            <div class="form-group">
              <label>Arma *</label>
              <select v-model="editForm.weapon" required>
                <option value="">Selecione</option>
                <option v-for="weapon in weapons" :key="weapon.id" :value="weapon.id">
                  {{ weapon.name }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Skin *</label>
              <select v-model="editForm.skin" required>
                <option value="">Selecione</option>
                <option v-for="skin in skins" :key="skin.id" :value="skin.id">
                  {{ skin.name }}
                </option>
              </select>
            </div>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label>Desgaste *</label>
              <select v-model="editForm.wear" required>
                <option v-for="wear in wearOptions" :key="wear.value" :value="wear.value">
                  {{ wear.label }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Float Value</label>
              <input 
                type="number" 
                v-model="editForm.float_value" 
                step="0.00000001" 
                min="0" 
                max="1"
                placeholder="0.00000000 - 1.00000000"
              />
            </div>
          </div>

          <div class="form-row">
            <div class="form-group checkbox-group">
              <label>
                <input type="checkbox" v-model="editForm.stattrak" />
                StatTrak™
              </label>
            </div>
          </div>

          <div class="form-row">
            <div class="form-group">
              <label>Preço (R$) *</label>
              <input type="number" v-model="editForm.price" step="0.01" required />
            </div>

            <div class="form-group">
              <label>Estoque *</label>
              <input type="number" v-model="editForm.stock" min="0" required />
            </div>
          </div>

          <div class="form-group">
            <label>Descrição</label>
            <textarea v-model="editForm.description" rows="3"></textarea>
          </div>

          <div class="form-group">
            <label>Nova Imagem (deixe em branco para manter atual)</label>
            <input type="file" accept="image/*" @change="handleFileChange" />
            
            <div v-if="imagePreview" class="image-preview">
              <img :src="imagePreview" alt="Preview" />
            </div>
          </div>

          <div class="modal-actions">
            <button type="submit" class="btn-save" :disabled="loading">
              {{ loading ? 'Salvando...' : '💾 Salvar' }}
            </button>
            <button type="button" class="btn-cancel" @click="closeEditModal">
              Cancelar
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Modal de Delete -->
    <Teleport to="body">
      <div v-if="showDeleteModal" class="modal-overlay" @click.self="closeDeleteModal">
        <div class="modal-content delete-modal">
          <div class="modal-header">
            <h2>Confirmar Exclusão</h2>
            <button class="btn-close" @click="closeDeleteModal">×</button>
          </div>
          
          <div class="delete-body">
            <div class="warning-icon">⚠️</div>
            <p class="warning-text">Tem certeza que deseja deletar este produto?</p>
            
            <div v-if="deletingProduct" class="product-preview">
              <img v-if="deletingProduct.image" :src="deletingProduct.image" :alt="deletingProduct.weapon_name" />
              <div class="product-details">
                <strong>{{ getProductName(deletingProduct) }}</strong>
                <span class="price">{{ formatPrice(deletingProduct.price) }}</span>
              </div>
            </div>
            
            <p class="warning-message">Esta ação não pode ser desfeita!</p>
          </div>
          
          <div class="modal-actions">
            <button class="btn-cancel" @click="closeDeleteModal">Cancelar</button>
            <button class="btn-confirm-delete" @click="confirmDelete" :disabled="loading">
              {{ loading ? 'Deletando...' : 'Sim, Deletar' }}
            </button>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Modal de Adicionar -->
    <Teleport to="body">
      <div v-if="showAddModal" class="modal-overlay" @click.self="closeAddModal">
        <div class="modal-content">
          <div class="modal-header">
            <h2>Adicionar Novo Produto</h2>
            <button class="btn-close" @click="closeAddModal">×</button>
          </div>

          <form @submit.prevent="addProduct" class="edit-form">
            <div class="form-row">
              <div class="form-group">
                <label>Arma *</label>
                <select v-model="addForm.weapon" required>
                  <option value="">Selecione</option>
                  <option v-for="weapon in weapons" :key="weapon.id" :value="weapon.id">
                    {{ weapon.name }}
                  </option>
                </select>
              </div>

              <div class="form-group">
                <label>Skin *</label>
                <select v-model="addForm.skin" required>
                  <option value="">Selecione</option>
                  <option v-for="skin in skins" :key="skin.id" :value="skin.id">
                    {{ skin.name }}
                  </option>
                </select>
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Desgaste *</label>
                <select v-model="addForm.wear" required>
                  <option v-for="wear in wearOptions" :key="wear.value" :value="wear.value">
                    {{ wear.label }}
                  </option>
                </select>
              </div>

              <div class="form-group">
                <label>Float Value</label>
                <input 
                  type="number" 
                  v-model="addForm.float_value" 
                  step="0.00000001" 
                  min="0" 
                  max="1"
                  placeholder="0.00000000 - 1.00000000"
                />
              </div>
            </div>

            <div class="form-row">
              <div class="form-group checkbox-group">
                <label>
                  <input type="checkbox" v-model="addForm.stattrak" />
                  StatTrak™
                </label>
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Preço (R$) *</label>
                <input type="number" v-model="addForm.price" step="0.01" required />
              </div>

              <div class="form-group">
                <label>Estoque *</label>
                <input type="number" v-model="addForm.stock" min="0" required />
              </div>
            </div>

            <div class="form-group">
              <label>Descrição</label>
              <textarea v-model="addForm.description" rows="3"></textarea>
            </div>

            <div class="form-group">
              <label>Imagem *</label>
              <input type="file" accept="image/*" @change="handleAddFileChange" required />
              
              <div v-if="addImagePreview" class="image-preview">
                <img :src="addImagePreview" alt="Preview" />
              </div>
            </div>

            <div class="modal-actions">
              <button type="submit" class="btn-save" :disabled="loading">
                {{ loading ? 'Salvando...' : '💾 Adicionar' }}
              </button>
              <button type="button" class="btn-cancel" @click="closeAddModal">
                Cancelar
              </button>
            </div>
          </form>
        </div>
      </div>
    </Teleport>
  </main>

  <!-- Modal de Cadastro de Arma -->
  <Teleport to="body">
    <div v-if="showWeaponModal" class="modal-overlay" @click.self="closeWeaponModal">
      <div class="modal-content small-modal">
        <div class="modal-header">
          <h2>Cadastrar Nova Arma</h2>
          <button class="btn-close" @click="closeWeaponModal">×</button>
        </div>

        <form @submit.prevent="saveWeapon" class="edit-form">
          <div class="form-group">
            <label>Nome da Arma *</label>
            <input 
              v-model="weaponForm.name" 
              type="text" 
              placeholder="Ex: AK-47, M4A4, AWP"
              required 
            />
          </div>

          <div class="form-group">
            <label>Categoria *</label>
            <select v-model="weaponForm.category" required>
              <option value="">Selecione</option>
              <option v-for="category in categories" :key="category.id" :value="category.id">
                {{ category.name }}
              </option>
            </select>
          </div>

          <div class="modal-actions">
            <button type="button" class="btn-cancel" @click="closeWeaponModal">Cancelar</button>
            <button type="submit" class="btn-submit" :disabled="loading">
              {{ loading ? 'Salvando...' : 'Salvar Arma' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </Teleport>

  <!-- Modal de Cadastro de Skin -->
  <Teleport to="body">
    <div v-if="showSkinModal" class="modal-overlay" @click.self="closeSkinModal">
      <div class="modal-content small-modal">
        <div class="modal-header">
          <h2>Cadastrar Nova Skin</h2>
          <button class="btn-close" @click="closeSkinModal">×</button>
        </div>

        <form @submit.prevent="saveSkin" class="edit-form">
          <div class="form-group">
            <label>Nome da Skin *</label>
            <input 
              v-model="skinForm.name" 
              type="text" 
              placeholder="Ex: Asiimov, Redline, Dragon Lore"
              required 
            />
          </div>

          <div class="form-group">
            <label>Raridade *</label>
            <select v-model="skinForm.rarity" required>
              <option value="">Selecione</option>
              <option v-for="rarity in rarityOptions" :key="rarity" :value="rarity">
                {{ rarity }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Coleção</label>
            <input 
              v-model="skinForm.collection" 
              type="text" 
              placeholder="Ex: The Havoc Collection (opcional)"
            />
          </div>

          <div class="modal-actions">
            <button type="button" class="btn-cancel" @click="closeSkinModal">Cancelar</button>
            <button type="submit" class="btn-submit" :disabled="loading">
              {{ loading ? 'Salvando...' : 'Salvar Skin' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.admin-page {
  min-height: 100vh;
  background: #f5f5f5;
  padding: 100px 20px 80px;
}

.admin-container {
  max-width: 1400px;
  margin: 0 auto;
}

.admin-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 3rem;
}

.admin-container h1 {
  font-size: 2.5rem;
  margin: 0;
  color: #333;
  font-weight: 600;
}

.admin-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.admin-user {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.8rem 1.2rem;
  background: #f3f4f6;
  border-radius: 8px;
  color: #374151;
  font-weight: 600;
}

.admin-user i {
  color: #7c3aed;
  font-size: 1.1rem;
}

.btn-add {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.8rem 1.5rem;
  background: #7c3aed;
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 1rem;
}

.btn-add:hover {
  background: #6d28d9;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(124, 58, 237, 0.3);
}

.btn-add .icon {
  font-size: 1.2rem;
}

.btn-logout {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.8rem 1.5rem;
  background: #ef4444;
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 1rem;
}

.btn-logout:hover {
  background: #dc2626;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

/* Tabela de produtos */
.products-table {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.table-header,
.table-row {
  display: grid;
  grid-template-columns: 100px 1fr 150px 100px 120px;
  gap: 1rem;
  align-items: center;
  padding: 1rem 1.5rem;
}

.table-header {
  background: #f9fafb;
  font-weight: 600;
  color: #6b7280;
  text-transform: uppercase;
  font-size: 0.85rem;
  letter-spacing: 0.5px;
  border-bottom: 1px solid #e5e7eb;
}

.table-row {
  border-bottom: 1px solid #f3f4f6;
  color: #333;
  transition: all 0.2s ease;
}

.table-row:hover {
  background: #f9fafb;
}

.col-image img {
  width: 80px;
  height: 60px;
  object-fit: contain;
  border-radius: 8px;
  background: #f9fafb;
  padding: 0.3rem;
}

.col-name {
  font-size: 0.95rem;
  font-weight: 500;
}

.col-price {
  font-size: 1.2rem;
  font-weight: 700;
  color: #7c3aed;
}

.col-stock {
  text-align: center;
  font-weight: 500;
}

.col-actions {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
}

.btn-edit,
.btn-delete {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 8px;
  transition: all 0.2s ease;
}

.btn-edit {
  background: #eff6ff;
  color: #3b82f6;
}

.btn-edit:hover {
  background: #dbeafe;
}

.btn-delete {
  background: #fee;
  color: #ef4444;
}

.btn-delete:hover {
  background: #fecaca;
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  padding: 1rem;
}

.modal-content {
  background: white;
  border-radius: 12px;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #e5e7eb;
}

.modal-header h2 {
  color: #333;
  margin: 0;
  font-size: 1.5rem;
  font-weight: 600;
}

.btn-close {
  background: #fee;
  border: none;
  color: #ef4444;
  font-size: 1.5rem;
  width: 35px;
  height: 35px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
  font-weight: 300;
}

.btn-close:hover {
  background: #ef4444;
  color: white;
}

.edit-form {
  padding: 1.5rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-bottom: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group label {
  margin-bottom: 0.5rem;
  color: #374151;
  font-weight: 600;
  font-size: 0.9rem;
}

.form-group input,
.form-group select,
.form-group textarea {
  padding: 0.7rem;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  background: white;
  color: #333;
  font-size: 0.95rem;
  transition: all 0.2s ease;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #7c3aed;
  outline: none;
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1);
}

.checkbox-group {
  flex-direction: row;
  align-items: center;
  justify-content: center;
}

.checkbox-group label {
  display: flex;
  align-items: center;
  cursor: pointer;
  margin-bottom: 0;
}

.checkbox-group input[type="checkbox"] {
  margin-right: 0.5rem;
  width: 20px;
  height: 20px;
  cursor: pointer;
  accent-color: #7c3aed;
}

.image-preview {
  margin-top: 1rem;
  text-align: center;
}

.image-preview img {
  max-width: 200px;
  max-height: 150px;
  object-fit: contain;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  padding: 0.5rem;
  background: #f9fafb;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1.5rem;
}

.btn-save,
.btn-cancel {
  flex: 1;
  padding: 0.9rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 1rem;
}

.btn-save {
  background: #7c3aed;
  color: white;
}

.btn-save:hover:not(:disabled) {
  background: #6d28d9;
  transform: translateY(-2px);
}

.btn-save:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-cancel {
  background: #f3f4f6;
  color: #6b7280;
}

.btn-cancel:hover {
  background: #e5e7eb;
}

.loading,
.error {
  text-align: center;
  padding: 3rem;
  color: #666;
  font-size: 1.2rem;
}

.error {
  color: #ef4444;
}

/* Modal de Delete */
.delete-modal {
  max-width: 500px;
}

.delete-body {
  padding: 2rem 1.5rem;
  text-align: center;
}

.warning-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.warning-text {
  font-size: 1.2rem;
  color: #333;
  font-weight: 600;
  margin-bottom: 1.5rem;
}

.product-preview {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: #f9fafb;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1.5rem;
  text-align: left;
}

.product-preview img {
  width: 80px;
  height: 60px;
  object-fit: contain;
  border-radius: 6px;
  background: white;
  padding: 0.3rem;
}

.product-details {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
}

.product-details strong {
  color: #333;
  font-size: 0.95rem;
}

.product-details .price {
  color: #7c3aed;
  font-weight: 700;
  font-size: 1.1rem;
}

.warning-message {
  color: #ef4444;
  font-weight: 600;
  margin: 0;
  font-size: 0.95rem;
}

.btn-confirm-delete {
  flex: 1;
  padding: 0.9rem;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 1rem;
  background: #ef4444;
  color: white;
}

.btn-confirm-delete:hover:not(:disabled) {
  background: #dc2626;
  transform: translateY(-2px);
}

.btn-confirm-delete:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Responsividade */
@media (max-width: 1024px) {
  .table-header,
  .table-row {
    grid-template-columns: 80px 1fr 120px 80px 100px;
    gap: 0.5rem;
    padding: 1rem;
  }
}

@media (max-width: 768px) {
  .table-header {
    display: none;
  }

  .table-row {
    grid-template-columns: 1fr;
    gap: 0.8rem;
    text-align: center;
  }

  .col-actions {
    justify-content: center;
  }

  .form-row {
    grid-template-columns: 1fr;
  }
}

/* Tabs */
.tabs-container {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 2rem;
  background: white;
  padding: 0.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.tab {
  flex: 1;
  padding: 1rem 1.5rem;
  border: none;
  background: transparent;
  color: #6b7280;
  font-weight: 600;
  cursor: pointer;
  border-radius: 8px;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.tab:hover {
  background: #f3f4f6;
  color: #374151;
}

.tab.active {
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  color: white;
}

.tab-content {
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.section-header h2 {
  font-size: 1.8rem;
  color: #333;
  margin: 0;
}

/* Grid de Itens (Armas e Skins) */
.items-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1.5rem;
}

.item-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: all 0.3s ease;
}

.item-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 6px 16px rgba(124, 58, 237, 0.15);
}

.item-info h3 {
  font-size: 1.2rem;
  color: #1f2937;
  margin: 0 0 0.5rem 0;
}

.item-category,
.item-rarity {
  color: #7c3aed;
  font-weight: 600;
  font-size: 0.9rem;
  margin: 0;
}

.item-collection {
  color: #6b7280;
  font-size: 0.85rem;
  margin: 0.25rem 0 0 0;
}

.btn-delete-small {
  background: #fee;
  color: #ef4444;
  border: none;
  padding: 0.6rem 0.8rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 1rem;
}

.btn-delete-small:hover {
  background: #ef4444;
  color: white;
  transform: scale(1.1);
}

/* Modal pequeno para cadastros */
.small-modal {
  max-width: 500px;
}
</style>

