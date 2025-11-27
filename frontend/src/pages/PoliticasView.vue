<script setup>
</script>

<template>
  <main class="politicas-page">
    <div class="container">
      <div class="page-header">
        <h1>Política de Privacidade</h1>
        <p class="last-update">Última atualização: Novembro de 2025</p>
      </div>

      <div class="content">
        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-shield-alt"></i>
          </div>
          <h2>1. Informações que Coletamos</h2>
          <p>A CS Store coleta informações fornecidas diretamente por você ao realizar um pedido:</p>
          <ul>
            <li><strong>Dados Pessoais:</strong> Nome completo, e-mail, telefone e CPF</li>
            <li><strong>Informações de Pagamento:</strong> Método de pagamento escolhido (dados sensíveis não são armazenados)</li>
            <li><strong>Histórico de Compras:</strong> Produtos adquiridos e valores</li>
          </ul>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-lock"></i>
          </div>
          <h2>2. Como Usamos suas Informações</h2>
          <p>As informações coletadas são utilizadas para:</p>
          <ul>
            <li>Processar e confirmar seus pedidos</li>
            <li>Enviar confirmações e atualizações sobre suas compras</li>
            <li>Melhorar a experiência do usuário na plataforma</li>
            <li>Comunicar ofertas e novidades (com seu consentimento)</li>
            <li>Cumprir obrigações legais e contratuais</li>
          </ul>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-user-shield"></i>
          </div>
          <h2>3. Proteção de Dados</h2>
          <p>Implementamos medidas de segurança para proteger suas informações:</p>
          <ul>
            <li>Criptografia de dados sensíveis durante transmissão</li>
            <li>Acesso restrito às informações pessoais</li>
            <li>Monitoramento constante de possíveis vulnerabilidades</li>
            <li>Armazenamento seguro em servidores protegidos</li>
          </ul>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-share-alt"></i>
          </div>
          <h2>4. Compartilhamento de Informações</h2>
          <p>Seus dados <strong>não são vendidos</strong> a terceiros. Compartilhamos informações apenas quando:</p>
          <ul>
            <li>Necessário para processar pagamentos (com gateways seguros)</li>
            <li>Exigido por lei ou ordem judicial</li>
            <li>Com seu consentimento explícito</li>
          </ul>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-cookie-bite"></i>
          </div>
          <h2>5. Cookies e Tecnologias</h2>
          <p>Utilizamos cookies e tecnologias semelhantes para:</p>
          <ul>
            <li>Manter sua sessão ativa e carrinho de compras</li>
            <li>Melhorar a navegação e funcionalidades do site</li>
            <li>Analisar o comportamento de uso (de forma anônima)</li>
          </ul>
          <p>Você pode desabilitar cookies nas configurações do seu navegador, mas isso pode afetar algumas funcionalidades.</p>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-user-check"></i>
          </div>
          <h2>6. Seus Direitos</h2>
          <p>De acordo com a LGPD (Lei Geral de Proteção de Dados), você tem direito a:</p>
          <ul>
            <li>Acessar seus dados pessoais armazenados</li>
            <li>Corrigir informações incompletas ou desatualizadas</li>
            <li>Solicitar a exclusão de seus dados</li>
            <li>Revogar consentimento para uso de dados</li>
            <li>Portabilidade dos dados para outro fornecedor</li>
          </ul>
        </section>

        <section class="policy-section">
          <div class="section-icon">
            <i class="fas fa-envelope"></i>
          </div>
          <h2>7. Contato</h2>
          <p>Para exercer seus direitos ou esclarecer dúvidas sobre privacidade:</p>
          <div class="contact-box">
            <p><strong>E-mail:</strong> privacidade@csstore.com</p>
            <p><strong>Equipe:</strong> Consulte nossa <router-link to="/contato">página de contato</router-link></p>
          </div>
        </section>

        <section class="policy-section highlight">
          <div class="section-icon">
            <i class="fas fa-info-circle"></i>
          </div>
          <h2>Projeto Acadêmico</h2>
          <p>A CS Store é um projeto educacional desenvolvido para fins acadêmicos. Os dados coletados são utilizados exclusivamente no contexto do projeto e não são comercializados ou utilizados para fins lucrativos.</p>
        </section>
      </div>
    </div>
  </main>
</template>

<style scoped>
.politicas-page {
  min-height: calc(100vh - 80px);
  background: #f9fafb;
  padding: 4rem 2rem;
}

.container {
  max-width: 900px;
  margin: 0 auto;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
}

.page-header h1 {
  font-size: 3rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.last-update {
  color: #6b7280;
  font-size: 0.95rem;
}

.content {
  background: white;
  border-radius: 20px;
  padding: 3rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.policy-section {
  margin-bottom: 3rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid #e5e7eb;
}

.policy-section:last-child {
  border-bottom: none;
  margin-bottom: 0;
}

.section-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1.5rem;
}

.section-icon i {
  font-size: 1.5rem;
  color: white;
}

.policy-section h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
}

.policy-section p {
  color: #4b5563;
  line-height: 1.8;
  margin-bottom: 1rem;
}

.policy-section ul {
  list-style: none;
  padding-left: 0;
}

.policy-section ul li {
  color: #4b5563;
  line-height: 1.8;
  padding-left: 1.5rem;
  position: relative;
  margin-bottom: 0.5rem;
}

.policy-section ul li::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0.6rem;
  width: 6px;
  height: 6px;
  background: #7c3aed;
  border-radius: 50%;
}

.contact-box {
  background: #f9fafb;
  padding: 1.5rem;
  border-radius: 12px;
  border-left: 4px solid #7c3aed;
  margin-top: 1rem;
}

.contact-box p {
  margin-bottom: 0.5rem;
}

.contact-box a {
  color: #7c3aed;
  text-decoration: none;
  font-weight: 600;
}

.contact-box a:hover {
  text-decoration: underline;
}

.highlight {
  background: linear-gradient(135deg, rgba(124, 58, 237, 0.1) 0%, rgba(167, 139, 250, 0.1) 100%);
  padding: 2rem;
  border-radius: 12px;
  border: 2px solid rgba(124, 58, 237, 0.2);
}

@media (max-width: 768px) {
  .politicas-page {
    padding: 2rem 1rem;
  }

  .page-header h1 {
    font-size: 2rem;
  }

  .content {
    padding: 2rem 1.5rem;
  }

  .policy-section h2 {
    font-size: 1.3rem;
  }
}
</style>