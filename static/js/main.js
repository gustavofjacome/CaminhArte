/* CaminArte — interações de interface */
document.addEventListener("DOMContentLoaded", () => {
    /* Cabeçalho com sombra ao rolar ------------------------------------- */
    const header = document.getElementById("siteHeader");
    if (header) {
        const atualizarHeader = () => {
            header.classList.toggle("is-scrolled", window.scrollY > 8);
        };
        atualizarHeader();
        window.addEventListener("scroll", atualizarHeader, { passive: true });
    }

    /* Mensagens: fechamento automático ---------------------------------- */
    document.querySelectorAll(".messages-wrap .alert").forEach((alerta, indice) => {
        window.setTimeout(() => {
            if (window.bootstrap && bootstrap.Alert) {
                bootstrap.Alert.getOrCreateInstance(alerta).close();
            }
        }, 6500 + indice * 400);
    });

    /* Mostrar/ocultar senha --------------------------------------------- */
    document.querySelectorAll(".btn-toggle-senha").forEach((botao) => {
        botao.addEventListener("click", () => {
            const campo = document.getElementById(botao.dataset.target);
            if (!campo) return;

            const mostrando = campo.type === "text";
            campo.type = mostrando ? "password" : "text";
            botao.setAttribute("aria-label", mostrando ? "Mostrar senha" : "Ocultar senha");

            const icone = botao.querySelector("i");
            if (icone) {
                icone.className = mostrando ? "bi bi-eye" : "bi bi-eye-slash";
            }
        });
    });

    /* Confirmação obrigatória antes de concluir a inscrição ------------- */
    const formularioInscricao = document.querySelector(".form-card form");
    if (formularioInscricao) {
        const confirmacao = formularioInscricao.querySelector("#confirmarDados");
        if (confirmacao) {
            formularioInscricao.addEventListener("submit", (evento) => {
                if (!confirmacao.checked) {
                    evento.preventDefault();
                    confirmacao.classList.add("is-invalid");
                    confirmacao.focus();

                    let aviso = formularioInscricao.querySelector(".aviso-confirmacao");
                    if (!aviso) {
                        aviso = document.createElement("div");
                        aviso.className = "invalid-feedback d-block aviso-confirmacao";
                        aviso.textContent = "É necessário confirmar os dados para concluir a inscrição.";
                        confirmacao.closest(".form-check").appendChild(aviso);
                    }
                }
            });

            confirmacao.addEventListener("change", () => {
                if (confirmacao.checked) {
                    confirmacao.classList.remove("is-invalid");
                    const aviso = formularioInscricao.querySelector(".aviso-confirmacao");
                    if (aviso) aviso.remove();
                }
            });
        }
    }

    /* Datas: restringe o prazo de inscrição ao início do evento --------- */
    const dataEvento = document.getElementById("id_data_hora");
    const dataFim = document.getElementById("id_data_fim_inscricao");

    if (dataEvento && dataFim) {
        const sincronizarLimites = () => {
            if (dataEvento.value) {
                dataFim.max = dataEvento.value;
                dataFim.classList.toggle(
                    "is-invalid",
                    Boolean(dataFim.value) && dataFim.value >= dataEvento.value
                );
            } else {
                dataFim.removeAttribute("max");
                dataFim.classList.remove("is-invalid");
            }
        };

        dataEvento.addEventListener("change", sincronizarLimites);
        dataFim.addEventListener("change", sincronizarLimites);
        sincronizarLimites();
    }

    /* Contadores da página inicial -------------------------------------- */
    const contadores = document.querySelectorAll(".hero__stat strong");
    if (contadores.length && "IntersectionObserver" in window) {
        const animar = (elemento) => {
            const destino = Number.parseInt(elemento.textContent.replace(/\D/g, ""), 10);
            if (!Number.isFinite(destino) || destino <= 0) return;

            const inicio = performance.now();
            const duracao = 1100;

            const passo = (agora) => {
                const progresso = Math.min((agora - inicio) / duracao, 1);
                const suavizado = 1 - Math.pow(1 - progresso, 3);
                elemento.textContent = Math.round(destino * suavizado);
                if (progresso < 1) requestAnimationFrame(passo);
            };

            requestAnimationFrame(passo);
        };

        const observador = new IntersectionObserver((entradas, obs) => {
            entradas.forEach((entrada) => {
                if (entrada.isIntersecting) {
                    animar(entrada.target);
                    obs.unobserve(entrada.target);
                }
            });
        }, { threshold: 0.6 });

        contadores.forEach((contador) => observador.observe(contador));
    }
});
