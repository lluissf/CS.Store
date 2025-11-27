<script setup>
const teamMembers = [
  {
    name: 'Luís Felipe Ferreira da Silva',
    role: 'Desenvolvedor Full Stack',
    email: 'luis.felipe.ferreira.da.silva.if@gmail.com',
    github: 'lluissf',
    phone: '(47) 9 9262-8437',
    image: '/team/luis.jpg' // Coloque a imagem em frontend/public/team/
  },
  {
    name: 'José Enio Segundo',
    role: 'Desenvolvedor Full Stack',
    email: 'josesegundo2666@gmail.com',
    github: 'JoseEnioSegundo',
    phone: '(47) 9 9669-1980',
    image: '/team/jose.jpg' // Coloque a imagem em frontend/public/team/
  },
  {
    name: 'Tomas Locatelli',
    role: 'Desenvolvedor Full Stack',
    email: 'tomaslocatelliifc@gmail.com',
    github: 'tom-locatelli47',
    phone: '(47) 9 9668-9464',
    image: '/team/tomas.jpg' // Coloque a imagem em frontend/public/team/
  }
]
</script>

<template>
  <main class="contato-page">
    <div class="container">
      <div class="page-header">
        <h1>Nossa Equipe</h1>
        <p>Conheça os desenvolvedores por trás da CS Store</p>
      </div>

      <div class="team-grid">
        <div class="team-card" v-for="member in teamMembers" :key="member.github">
          <div class="card-image">
            <img :src="member.image" :alt="member.name" />
          </div>
          <div class="card-content">
            <h2>{{ member.name }}</h2>
            <p class="role">{{ member.role }}</p>
            
            <div class="contact-info">
              <div class="info-item">
                <i class="fas fa-envelope"></i>
                <a :href="`mailto:${member.email}`">{{ member.email }}</a>
              </div>
              <div class="info-item">
                <i class="fab fa-github"></i>
                <a :href="`https://github.com/${member.github}`" target="_blank">{{ member.github }}</a>
              </div>
              <div class="info-item">
                <i class="fas fa-phone"></i>
                <span>{{ member.phone }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </main>
</template>

<style scoped>
.contato-page {
  min-height: calc(100vh - 80px);
  background: #ffffff;
  padding: 4rem 2rem;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  text-align: center;
  margin-bottom: 4rem;
}

.page-header h1 {
  font-size: 3rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
}

.page-header p {
  font-size: 1.2rem;
  color: #6b7280;
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2.5rem;
  max-width: 1200px;
  margin: 0 auto;
}

.team-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
  border: 1px solid #e5e7eb;
}

.team-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 12px 24px rgba(124, 58, 237, 0.15);
}

.card-image {
  width: 100%;
  height: 300px;
  overflow: hidden;
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.team-card:hover .card-image img {
  transform: scale(1.05);
}

.card-content {
  padding: 2rem;
}

.card-content h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.role {
  color: #7c3aed;
  font-weight: 600;
  font-size: 1rem;
  margin-bottom: 1.5rem;
}

.contact-info {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: #4b5563;
  font-size: 0.95rem;
}

.info-item i {
  color: #7c3aed;
  width: 20px;
  font-size: 1.1rem;
}

.info-item a {
  color: #4b5563;
  text-decoration: none;
  transition: color 0.3s ease;
  word-break: break-all;
}

.info-item a:hover {
  color: #7c3aed;
}

@media (max-width: 768px) {
  .contato-page {
    padding: 2rem 1rem;
  }

  .page-header h1 {
    font-size: 2rem;
  }

  .page-header p {
    font-size: 1rem;
  }

  .team-grid {
    grid-template-columns: 1fr;
    gap: 2rem;
  }

  .card-image {
    height: 250px;
  }
}
</style>
