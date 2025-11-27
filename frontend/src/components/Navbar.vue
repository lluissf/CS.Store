<script setup>
import { RouterLink } from 'vue-router'
import { useCartStore } from '@/stores/cart'

const cartStore = useCartStore()
</script>

<template>
  <header>

    <RouterLink to="/" class="logo">
      <i class="fas fa-store"></i>
      <h2>CS Store</h2>
    </RouterLink>

    <ul>
      <li><RouterLink to="/"><i class="fas fa-home"></i> Início</RouterLink></li>
      <li><RouterLink to="/admin" class="admin-link"><i class="fas fa-cog"></i> Admin</RouterLink></li>
      <li class="cart-item">
        <RouterLink to="/carrinho" class="cart-link">
          <i class="fas fa-shopping-cart"></i>
          <span v-if="cartStore.itemCount > 0" class="cart-badge">{{ cartStore.itemCount }}</span>
        </RouterLink>
      </li>
    </ul>
  </header>
</template>



<style scoped>
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.2rem 3rem;
  background: #ffffff;
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 1001;
  box-sizing: border-box;
  border-bottom: 1px solid #e5e5e5;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}

header h2 {
  margin: 0;
  font-size: 1.5rem;
  font-weight: 600;
  color: #1a1a1a;
  letter-spacing: -0.5px;
}

header .logo {
  text-decoration: none;
  color: #1a1a1a;
  transition: color 0.2s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

header .logo i {
  font-size: 1.8rem;
  color: #7c3aed;
}

header .logo:hover h2 {
  color: #7c3aed;
}

header ul {
  list-style: none;
  display: flex;
  gap: 2rem;
  margin: 0;
  padding: 0;
  align-items: center;
}

header ul li a {
  color: #666;
  text-decoration: none;
  font-weight: 500;
  font-size: 0.95rem;
  transition: color 0.2s ease;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

header ul li a i {
  font-size: 1rem;
}

header ul li a.router-link-active {
  color: #0066ff;
  background: #f0f7ff;
}

header ul li a:hover {
  color: #0066ff;
}

.admin-link {
  color: #ff6b00 !important;
}

.admin-link:hover {
  color: #ff8800 !important;
}

.admin-link.router-link-active {
  background: #fff5f0 !important;
}

.cart-item {
  position: relative;
}

.cart-link {
  font-size: 1.2rem !important;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0.5rem 1rem !important;
  gap: 0 !important;
}

.cart-badge {
  position: absolute;
  top: -4px;
  right: -4px;
  background: #ff4444;
  color: white;
  border-radius: 10px;
  min-width: 18px;
  height: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.7rem;
  font-weight: 600;
  padding: 0 4px;
}

@media (max-width: 768px) {
  header {
    padding: 1rem 1.5rem;
  }
  
  header ul {
    gap: 1rem;
  }
}
</style>
