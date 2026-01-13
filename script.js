const form = document.getElementById("form-transacao");
const tipoInput = document.getElementById("tipo");
const descricaoInput = document.getElementById("descricao");
const valorInput = document.getElementById("valor");
const listaTransacoes = document.getElementById("lista-transacoes");
const saldo = document.getElementById("saldo");

function atualizarTela(transacoes) {
    listaTransacoes.innerHTML = ""; // limpa lista
    
    let saldoAtual = 0;

    transacoes.forEach(t => {
        if (t.tipo === "entrada") {
            saldoAtual += Number(t.valor);
        } else {
            saldoAtual -= Number(t.valor);
        }

        const li = document.createElement("li");
        li.textContent = `${t.tipo.toUpperCase()} - ${t.descricao} : R$ ${t.valor}`;
        listaTransacoes.appendChild(li);
    });

    saldo.textContent = saldoAtual.toFixed(2);
}

async function pegarTransacoes() {
    const resposta = await fetch("http://127.0.0.1:5000/transacoes");
    const dados = await resposta.json();
    atualizarTela(dados);
}

form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const novaTransacao = {
        tipo: tipoInput.value,
        descricao: descricaoInput.value,
        valor: valorInput.value
    };

    await fetch("http://127.0.0.1:5000/transacoes", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(novaTransacao)
    });

    // limpa inputs
    descricaoInput.value = "";
    valorInput.value = "";

    // atualiza a lista
    pegarTransacoes();
});

// chama ao iniciar
pegarTransacoes();

