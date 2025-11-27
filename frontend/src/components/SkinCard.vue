<script setup>
import { computed } from 'vue'

const props = defineProps({
  skin: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['buy'])

const formatPrice = (price) => {
  return parseFloat(price).toLocaleString('pt-BR', {
    style: 'currency',
    currency: 'BRL'
  })
}

// Gerar float aleatório para demonstração (0.00 - 1.00)
const floatValue = computed(() => {
  return (Math.random()).toFixed(4)
})

// Determinar condição baseada no float
const condition = computed(() => {
  const float = parseFloat(floatValue.value)
  if (float <= 0.07) return 'Factory New'
  if (float <= 0.15) return 'Minimal Wear'
  if (float <= 0.38) return 'Field-Tested'
  if (float <= 0.45) return 'Well-Worn'
  return 'Battle-Scarred'
})

// Cor da condição
const conditionColor = computed(() => {
  const float = parseFloat(floatValue.value)
  if (float <= 0.07) return '#00ff00'
  if (float <= 0.15) return '#66ff00'
  if (float <= 0.38) return '#ffcc00'
  if (float <= 0.45) return '#ff6600'
  return '#ff0000'
})

// Raridade aleatória para demonstração
const rarities = ['Consumer Grade', 'Industrial Grade', 'Mil-Spec', 'Restricted', 'Classified', 'Covert', 'Contraband']
const rarityColors = {
  'Consumer Grade': '#b0c3d9',
  'Industrial Grade': '#5e98d9',
  'Mil-Spec': '#4b69ff',
  'Restricted': '#8847ff',
  'Classified': '#d32ce6',
  'Covert': '#eb4b4b',
  'Contraband': '#e4ae39'
}

const rarity = computed(() => {
  return rarities[Math.floor(Math.random() * rarities.length)]
})

const rarityColor = computed(() => {
  return rarityColors[rarity.value]
})

const handleBuy = () => {
  emit('buy', props.skin)
}
</script>

<template>
  <div class="skin-card" :style="{ '--rarity-color': rarityColor }">
    <div class="card-header">
      <span class="rarity-badge" :style="{ backgroundColor: rarityColor }">
        {{ rarity }}
      </span>
    </div>
    
    <div class="image-container">
      <img :src="skin.image" :alt="skin.name" />
      <div class="image-overlay">
        <span class="inspect-text">Inspecionar</span>
      </div>
    </div>

    <div class="card-content">
      <h3 class="skin-name">{{ skin.name }}</h3>
      
      <div class="skin-stats">
        <div class="stat-item">
          <span class="stat-label">Float:</span>
          <span class="stat-value" :style="{ color: conditionColor }">{{ floatValue }}</span>
        </div>
        <div class="stat-item">
          <span class="stat-label">Condição:</span>
          <span class="stat-value condition" :style="{ color: conditionColor }">{{ condition }}</span>
        </div>
      </div>

      <div class="card-footer">
        <p class="price">{{ formatPrice(skin.price) }}</p>
        <button class="btn-buy" @click="handleBuy">
          <span class="btn-text">Comprar</span>
          <span class="btn-icon">🛒</span>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.skin-card {
  background: linear-gradient(145deg, rgba(20, 20, 30, 0.95), rgba(30, 30, 45, 0.95));
  border-radius: 16px;
  overflow: hidden;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  border: 2px solid rgba(255, 255, 255, 0.05);
  position: relative;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.skin-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, 
    var(--rarity-color) 0%, 
    transparent 50%, 
    var(--rarity-color) 100%
  );
  opacity: 0.8;
}

.skin-card:hover {
  transform: translateY(-10px) scale(1.02);
  border-color: var(--rarity-color);
  box-shadow: 
    0 8px 30px rgba(0, 0, 0, 0.5),
    0 0 20px var(--rarity-color);
}

.card-header {
  padding: 12px 16px;
  display: flex;
  justify-content: flex-end;
}

.rarity-badge {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 0.75rem;
  font-weight: bold;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: white;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
}

.image-container {
  position: relative;
  padding: 20px;
  background: linear-gradient(180deg, rgba(10, 10, 20, 0.5), rgba(20, 20, 35, 0.8));
  overflow: hidden;
}

.image-container img {
  width: 100%;
  height: 200px;
  object-fit: contain;
  transition: transform 0.4s ease;
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.5));
}

.skin-card:hover .image-container img {
  transform: scale(1.1) rotate(2deg);
}

.image-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, transparent, rgba(0, 0, 0, 0.8));
  display: flex;
  align-items: flex-end;
  justify-content: center;
  padding-bottom: 20px;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.skin-card:hover .image-overlay {
  opacity: 1;
}

.inspect-text {
  color: white;
  font-weight: bold;
  text-transform: uppercase;
  font-size: 0.9rem;
  letter-spacing: 1px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.8);
}

.card-content {
  padding: 20px;
}

.skin-name {
  font-size: 1.1rem;
  margin-bottom: 16px;
  color: white;
  font-weight: 600;
  text-align: center;
  min-height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.skin-stats {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 16px;
  padding: 12px;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.stat-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-label {
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.stat-value {
  font-weight: bold;
  font-size: 0.95rem;
  font-family: 'Courier New', monospace;
}

.stat-value.condition {
  font-size: 0.85rem;
  text-align: right;
}

.card-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.price {
  font-size: 1.5rem;
  color: #ffd700;
  font-weight: bold;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
  margin: 0;
}

.btn-buy {
  flex: 1;
  padding: 12px 20px;
  font-size: 0.95rem;
  color: white;
  background: linear-gradient(135deg, #0077ff, #00d4ff);
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: bold;
  text-transform: uppercase;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 4px 12px rgba(0, 119, 255, 0.3);
  position: relative;
  overflow: hidden;
}

.btn-buy::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, transparent, rgba(255, 255, 255, 0.2));
  transform: translateX(-100%);
  transition: transform 0.3s ease;
}

.btn-buy:hover::before {
  transform: translateX(100%);
}

.btn-buy:hover {
  background: linear-gradient(135deg, #0099ff, #00ffff);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 200, 255, 0.5);
}

.btn-buy:active {
  transform: translateY(0);
}

.btn-icon {
  font-size: 1.1rem;
}

/* Animação de entrada */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.skin-card {
  animation: fadeInUp 0.6s ease-out;
}
</style>
