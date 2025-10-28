// Vagas simuladas
const vagas = [
  {
    empresa: "Supermercado Central",
    titulo: "Atendente de Caixa",
    descricao: "Atendimento ao cliente, registro de produtos e controle de caixa.",
    local: "Centro - Oiapoque/AP",
    experiencia: "com",
    contato: "https://wa.me/5596987654321"
  },
  {
    empresa: "Loja Moda Jovem",
    titulo: "Vendedora",
    descricao: "Atendimento ao cliente, organização de produtos.",
    local: "Bairro do Comércio - Oiapoque/AP",
    experiencia: "sem",
    contato: "mailto:modajovem@gmail.com"
  },
  {
    empresa: "Restaurante Sabor do Norte",
    titulo: "Auxiliar de Cozinha",
    descricao: "Apoiar no preparo dos pratos e na limpeza da cozinha.",
    local: "Av. Principal - Oiapoque/AP",
    experiencia: "sem",
    contato: "Presencialmente no local"
  }
];

function exibirVagas(lista) {
  const container = document.getElementById("vagasContainer");
  container.innerHTML = "";
  lista.forEach(vaga => {
    container.innerHTML += `
      <div class="vaga">
        <h3>${vaga.titulo}</h3>
        <p><strong>Empresa:</strong> ${vaga.empresa}</p>
        <p><strong>Descrição:</strong> ${vaga.descricao}</p>
        <p><strong>Local:</strong> ${vaga.local}</p>
        <p><strong>Enviar currículo:</strong> ${
          vaga.contato.startsWith("http") ? `<a href="${vaga.contato}" target="_blank">WhatsApp</a>` :
          vaga.contato.startsWith("mailto") ? `<a href="${vaga.contato}">E-mail</a>` :
          vaga.contato
        }</p>
      </div>
    `;
  });
}

document.getElementById("searchBtn").addEventListener("click", () => {
  const termo = document.getElementById("searchInput").value.toLowerCase();
  const filtro = document.getElementById("filterSelect").value;
  const filtradas = vagas.filter(vaga => {
    const correspondeBusca = vaga.titulo.toLowerCase().includes(termo) || vaga.empresa.toLowerCase().includes(termo);
    const correspondeFiltro = filtro === "todas" || vaga.experiencia === filtro;
    return correspondeBusca && correspondeFiltro;
  });
  exibirVagas(filtradas);
});

// Exibe todas as vagas ao carregar
exibirVagas(vagas);
