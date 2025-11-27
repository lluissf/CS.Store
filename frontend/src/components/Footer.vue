<template>
  <footer>
    <div class="footer-container">
      <div class="footer-section">
        <h3>CS Store</h3>
        <p>As melhores skins de CS2 com os melhores preços do mercado.</p>
      </div>
      
      <div class="footer-section">
        <h4><i class="fas fa-link"></i> Links Rápidos</h4>
        <ul>
          <li><router-link to="/"><i class="fas fa-home"></i> Home</router-link></li>
          <li><router-link to="/admin"><i class="fas fa-cog"></i> Admin</router-link></li>
        </ul>
      </div>
      
      <div class="footer-section">
        <h4><i class="fas fa-info-circle"></i> Suporte</h4>
        <ul>
          <li><router-link to="/sobre"><i class="fas fa-users"></i> Sobre Nós</router-link></li>
          <li><router-link to="/contato"><i class="fas fa-envelope"></i> Contato</router-link></li>
          <li><router-link to="#"><i class="fas fa-shield-alt"></i> Política de Privacidade</router-link></li>
        </ul>
      </div>
      
      <div class="footer-section">
        <h4><i class="fas fa-share-alt"></i> Redes Sociais</h4>
        <div class="social-links">
          <a href="#" aria-label="Facebook"><i class="fab fa-facebook"></i></a>
          <a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a>
          <a href="#" aria-label="Instagram"><i class="fab fa-instagram"></i></a>
          <a href="#" aria-label="Discord"><i class="fab fa-discord"></i></a>
        </div>
      </div>
    </div>
    
    <div class="footer-bottom">
      <p>&copy; 2025 CS Store. Todos os direitos reservados.</p>
    </div>
  </footer>
</template>

<script setup>
</script>

<style scoped>
footer {
  background: #1a1a1a;
  color: #e5e5e5;
  padding: 3rem 0 0;
  margin-top: 4rem;
  width: 100%;
}

.footer-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem 2rem;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 2.5rem;
}

.footer-section h3 {
  color: #7c3aed;
  font-size: 1.5rem;
  margin: 0 0 0.5rem 0;
  font-weight: 700;
}

.footer-section h4 {
  color: #fff;
  font-size: 1.1rem;
  margin: 0 0 1rem 0;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.footer-section h4 i {
  color: #7c3aed;
}

.footer-section p {
  color: #9ca3af;
  line-height: 1.6;
  margin: 0;
  font-size: 0.95rem;
}

.footer-section ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.footer-section ul li {
  margin-bottom: 0.6rem;
}

.footer-section a {
  color: #9ca3af;
  text-decoration: none;
  transition: color 0.2s ease;
  font-size: 0.95rem;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.footer-section a:hover {
  color: #7c3aed;
}

.social-links {
  display: flex;
  gap: 1rem;
}

.social-links a {
  font-size: 1.5rem;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  background: #2a2a2a;
  transition: all 0.3s ease;
}

.social-links a:hover {
  background: #7c3aed;
  color: #fff;
  transform: translateY(-3px);
}

.footer-bottom {
  border-top: 1px solid #2a2a2a;
  padding: 1.5rem 2rem;
  text-align: center;
}

.footer-bottom p {
  margin: 0;
  color: #6b7280;
  font-size: 0.9rem;
}

@media (max-width: 768px) {
  .footer-container {
    grid-template-columns: 1fr;
    gap: 2rem;
    text-align: center;
  }
  
  .social-links {
    justify-content: center;
  }
  
  footer {
    padding: 2rem 0 0;
  }
}
</style>
