<script setup>
import { ref, onMounted } from 'vue'
import axios from '@/Plugins/axios'

// Dados carregados do backend
const weapons = ref([])
const skins = ref([])
const categories = ref([])

// Campos do formulário
const selectedWeapon = ref('')
const selectedSkin = ref('')
const selectedWear = ref('FN')
const stattrak = ref(false)
const price = ref('')
const stock = ref(1)
const description = ref('')
const imageFile = ref(null)
const imagePreview = ref('')

// Estados de UI
const loading = ref(false)
const message = ref('')
const messageType = ref('') // 'success' ou 'error'

// Opções de wear
const wearOptions = [
  { value: 'FN', label: 'Factory New' },
  { value: 'MW', label: 'Minimal Wear' },
  { value: 'FT', label: 'Field-Tested' },
  { value: 'WW', label: 'Well-Worn' },
  { value: 'BS', label: 'Battle-Scarred' }
]

// Carregar dados do backend
onMounted(async () => {
  try {
    const [weaponsRes, skinsRes, categoriesRes] = await Promise.all([
      axios.get('/armas'),
      axios.get('/skins'),
      axios.get('/categorias')
    ])
    
    weapons.value = weaponsRes.data
    skins.value = skinsRes.data
    categories.value = categoriesRes.data
    
    console.log('Dados carregados:', { weapons: weapons.value, skins: skins.value })
  } catch (error) {
    console.error('Erro ao carregar dados:', error)
    showMessage('Erro ao carregar dados do servidor', 'error')
  }
})

// Handler para seleção de arquivo
function handleFileChange(event) {
  const file = event.target.files[0]
  if (file) {
    imageFile.value = file
    
    // Criar preview
    const reader = new FileReader()
    reader.onload = (e) => {
      imagePreview.value = e.target.result
    }
    reader.readAsDataURL(file)
  }
}

// Limpar preview de imagem
function clearImage() {
  imageFile.value = null
  imagePreview.value = ''
  const fileInput = document.getElementById('image')
  if (fileInput) fileInput.value = ''
}

// Mostrar mensagem temporária
function showMessage(msg, type) {
  message.value = msg
  messageType.value = type
  setTimeout(() => {
    message.value = ''
    messageType.value = ''
  }, 5000)
}

// Função para enviar o formulário
async function handleSubmit() {
  if (!selectedWeapon.value || !selectedSkin.value) {
    showMessage('Por favor, selecione uma arma e uma skin', 'error')
    return
  }
  
  if (!imageFile.value) {
    showMessage('Por favor, anexe uma imagem', 'error')
    return
  }
  
  loading.value = true
  
  try {
    // Criar FormData para enviar arquivo
    const formData = new FormData()
    formData.append('weapon', selectedWeapon.value)
    formData.append('skin', selectedSkin.value)
    formData.append('wear', selectedWear.value)
    formData.append('stattrak', stattrak.value)
    formData.append('price', price.value)
    formData.append('stock', stock.value)
    formData.append('description', description.value)
    formData.append('image', imageFile.value)
    
    const response = await axios.post('/produtos/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    console.log('Produto criado:', response.data)
    showMessage('Skin adicionada com sucesso!', 'success')
    
    // Resetar formulário
    selectedWeapon.value = ''
    selectedSkin.value = ''
    selectedWear.value = 'FN'
    stattrak.value = false
    price.value = ''
    stock.value = 1
    description.value = ''
    clearImage()
  } catch (error) {
    console.error('Erro ao adicionar skin:', error)
    const errorMsg = error.response?.data?.detail || 'Erro ao adicionar skin. Verifique os dados.'
    showMessage(errorMsg, 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main>
    <section class="section_home">
      <div class="content_wrapper">
        <h2>Adicionar Nova Skin</h2>
        
        <!-- Mensagem de feedback -->
        <div v-if="message" :class="['message', messageType]">
          {{ message }}
        </div>
        
        <form @submit.prevent="handleSubmit" class="form_container">
          <!-- Weapon -->
          <div class="form_group">
            <label for="weapon">Arma *</label>
            <select id="weapon" v-model="selectedWeapon" required>
              <option value="">Selecione uma arma</option>
              <option v-for="weapon in weapons" :key="weapon.id" :value="weapon.id">
                {{ weapon.name }}
              </option>
            </select>
          </div>

          <!-- Skin -->
          <div class="form_group">
            <label for="skin">Skin *</label>
            <select id="skin" v-model="selectedSkin" required>
              <option value="">Selecione uma skin</option>
              <option v-for="skin in skins" :key="skin.id" :value="skin.id">
                {{ skin.name }} ({{ skin.rarity }})
              </option>
            </select>
          </div>

          <!-- Wear -->
          <div class="form_group">
            <label for="wear">Desgaste *</label>
            <select id="wear" v-model="selectedWear" required>
              <option v-for="wear in wearOptions" :key="wear.value" :value="wear.value">
                {{ wear.label }}
              </option>
            </select>
          </div>

          <!-- StatTrak -->
          <div class="form_group checkbox_group">
            <label for="stattrak">
              <input type="checkbox" id="stattrak" v-model="stattrak" />
              StatTrak™
            </label>
          </div>

          <!-- Preço -->
          <div class="form_group">
            <label for="price">Preço (R$) *</label>
            <input type="number" id="price" v-model="price" step="0.01" min="0" placeholder="0.00" required />
          </div>

          <!-- Estoque -->
          <div class="form_group">
            <label for="stock">Estoque *</label>
            <input type="number" id="stock" v-model="stock" min="0" placeholder="1" required />
          </div>

          <!-- Descrição -->
          <div class="form_group">
            <label for="description">Descrição</label>
            <textarea id="description" v-model="description" rows="3" placeholder="Detalhes adicionais..."></textarea>
          </div>

          <!-- Upload de Imagem -->
          <div class="form_group">
            <label for="image">Imagem *</label>
            <input 
              type="file" 
              id="image" 
              accept="image/*" 
              @change="handleFileChange"
              required
            />
            
            <!-- Preview da imagem -->
            <div v-if="imagePreview" class="image_preview">
              <img :src="imagePreview" alt="Preview" />
              <button type="button" @click="clearImage" class="btn_clear">✕</button>
            </div>
          </div>

          <button type="submit" class="btn_submit" :disabled="loading">
            {{ loading ? 'Enviando...' : 'Adicionar Skin' }}
          </button>
        </form>
      </div>
    </section>
  </main>
</template>

<style scoped>
.section_home {
  background: #f5f5f5;
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 100px 1rem 80px;
}

.content_wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  background: white;
  padding: 2rem;
  border-radius: 12px;
  max-width: 500px;
  width: 100%;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.section_home h2 {
  font-size: 1.8rem;
  margin: 0 0 1.5rem 0;
  color: #333;
  font-weight: 600;
}

/* Mensagem de feedback */
.message {
  width: 100%;
  padding: 0.8rem;
  border-radius: 8px;
  margin-bottom: 1rem;
  text-align: center;
  font-weight: 600;
}

.message.success {
  background: #d1fae5;
  color: #065f46;
  border: 1px solid #10b981;
}

.message.error {
  background: #fee2e2;
  color: #991b1b;
  border: 1px solid #ef4444;
}

.form_container {
  width: 100%;
}

.form_group {
  display: flex;
  flex-direction: column;
  margin-bottom: 1rem;
}

.form_group label {
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #374151;
  font-size: 0.9rem;
}

.form_group input[type="text"],
.form_group input[type="number"],
.form_group select,
.form_group textarea {
  padding: 0.7rem;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  outline: none;
  font-size: 0.95rem;
  background: white;
  color: #333;
  transition: all 0.2s ease;
  font-family: inherit;
}

.form_group input:focus,
.form_group select:focus,
.form_group textarea:focus {
  border-color: #7c3aed;
  box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.1);
}

.form_group input[type="file"] {
  padding: 0.7rem;
  border-radius: 8px;
  border: 2px dashed #e5e7eb;
  background: #f9fafb;
  color: #6b7280;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.2s ease;
}

.form_group input[type="file"]:hover {
  border-color: #7c3aed;
  background: #f3f4f6;
}

.form_group input[type="file"]::-webkit-file-upload-button {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  background: #7c3aed;
  color: white;
  cursor: pointer;
  font-weight: 600;
  margin-right: 1rem;
  transition: all 0.2s ease;
}

.form_group input[type="file"]::-webkit-file-upload-button:hover {
  background: #6d28d9;
}

.image_preview {
  position: relative;
  margin-top: 1rem;
  border-radius: 8px;
  overflow: hidden;
  max-width: 100%;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
}

.image_preview img {
  width: 100%;
  height: auto;
  max-height: 200px;
  object-fit: contain;
  display: block;
  padding: 1rem;
}

.btn_clear {
  position: absolute;
  top: 10px;
  right: 10px;
  background: #fee;
  color: #ef4444;
  border: none;
  border-radius: 6px;
  width: 32px;
  height: 32px;
  cursor: pointer;
  font-size: 1.2rem;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  font-weight: 300;
}

.btn_clear:hover {
  background: #ef4444;
  color: white;
}

.checkbox_group {
  flex-direction: row;
  align-items: center;
  background: #f9fafb;
  padding: 0.7rem;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
}

.checkbox_group label {
  display: flex;
  align-items: center;
  margin-bottom: 0;
  cursor: pointer;
  font-size: 0.95rem;
}

.checkbox_group input[type="checkbox"] {
  margin-right: 0.7rem;
  width: 20px;
  height: 20px;
  cursor: pointer;
  accent-color: #7c3aed;
}

::placeholder {
  color: #9ca3af;
}

.btn_submit {
  width: 100%;
  padding: 0.9rem;
  background: #7c3aed;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  color: white;
  transition: all 0.2s ease;
  margin-top: 1rem;
}

.btn_submit:hover:not(:disabled) {
  background: #6d28d9;
  transform: translateY(-2px);
}

.btn_submit:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  background: #9ca3af;
}

select {
  appearance: none;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath fill='%236b7280' d='M6 9L1 4h10z'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 1rem center;
  padding-right: 2.5rem;
}

select option {
  background-color: white;
  color: #333;
  padding: 0.5rem;
}

@media (max-width: 768px) {
  .content_wrapper {
    padding: 1.5rem;
    max-width: 100%;
  }
  
  .section_home h2 {
    font-size: 1.5rem;
  }
}
</style>
