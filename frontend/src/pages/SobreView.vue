<script setup>
</script>

<template>
  <main class="sobre-page">
    <div class="container">
      <div class="hero-section">
        <h1>Sobre a CS Store</h1>
        <p class="subtitle">Sua loja especializada em skins de Counter-Strike 2</p>
      </div>

      <div class="content-section">
        <div class="about-card">
          <div class="icon-box">
            <i class="fas fa-store"></i>
          </div>
          <h2>Quem Somos</h2>
          <p>A CS Store é uma plataforma de e-commerce desenvolvida como projeto acadêmico para a disciplina de Desenvolvimento Web II do curso de Bacharelado em Sistemas de Informação do IFC Campus Araquari.</p>
        </div>

        <div class="about-card">
          <div class="icon-box">
            <i class="fas fa-code"></i>
          </div>
          <h2>Tecnologias</h2>
          <p>O projeto integra tecnologias modernas: <strong>Django REST Framework</strong> no back-end para uma API robusta e escalável, e <strong>Vue.js 3</strong> no front-end para uma experiência de usuário fluida e reativa.</p>
        </div>

        <div class="about-card">
          <div class="icon-box">
            <i class="fas fa-bullseye"></i>
          </div>
          <h2>Objetivo</h2>
          <p>Criar uma plataforma completa de comércio eletrônico com funcionalidades reais: carrinho de compras, validação de estoque, processamento de pedidos e sistema de administração.</p>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.sobre-page {
  min-height: calc(100vh - 80px);
  background: #ffffff;
  padding: 4rem 2rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
}

.hero-section {
  text-align: center;
  margin-bottom: 4rem;
}

.hero-section h1 {
  font-size: 3.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.subtitle {
  font-size: 1.3rem;
  color: #6b7280;
}

.content-section {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  margin-bottom: 4rem;
}

.about-card {
  background: white;
  padding: 2.5rem;
  border-radius: 16px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  border: 1px solid #e5e7eb;
  transition: all 0.3s ease;
  text-align: center;
}

.about-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 24px rgba(124, 58, 237, 0.15);
}

.icon-box {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.icon-box i {
  font-size: 2rem;
  color: white;
}

.about-card h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
}

.about-card p {
  color: #4b5563;
  line-height: 1.6;
  font-size: 1rem;
}

.features-section {
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  padding: 3rem;
  border-radius: 20px;
  color: white;
}

.features-section h2 {
  text-align: center;
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 3rem;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
}

.feature-item {
  text-align: center;
  padding: 1.5rem;
}

.feature-item i {
  font-size: 3rem;
  margin-bottom: 1rem;
  opacity: 0.9;
}

.feature-item h3 {
  font-size: 1.2rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.feature-item p {
  opacity: 0.9;
  font-size: 0.95rem;
}

@media (max-width: 768px) {
  .sobre-page {
    padding: 2rem 1rem;
  }

  .hero-section h1 {
    font-size: 2.5rem;
  }

  .subtitle {
    font-size: 1.1rem;
  }

  .content-section {
    grid-template-columns: 1fr;
  }

  .features-section {
    padding: 2rem 1.5rem;
  }

  .features-section h2 {
    font-size: 2rem;
  }

  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style>