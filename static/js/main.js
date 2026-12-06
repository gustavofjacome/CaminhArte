/* CaminArte — interações de interface */
document.addEventListener("DOMContentLoaded", () => {
    const atualizarLogos = () => {
        const temaEscuro = document.body.classList.contains("accessibility-dark");
        document.querySelectorAll("[data-logo-light][data-logo-dark]").forEach((logo) => {
            const atributo = logo.tagName === "LINK" ? "href" : "src";
            const imagem = temaEscuro ? logo.dataset.logoDark : logo.dataset.logoLight;
            if (logo.getAttribute(atributo) !== imagem) {
                logo.setAttribute(atributo, imagem);
            }
        });
    };

    atualizarLogos();

    /* Controles de acessibilidade --------------------------------------- */
    document.querySelectorAll("[data-text-size]").forEach((botao) => {
        botao.addEventListener("click", () => {
            const acao = botao.dataset.textSize;
            if (acao === "reset") {
                document.documentElement.style.fontSize = "";
                return;
            }

            const atual = Number.parseFloat(
                window.getComputedStyle(document.documentElement).fontSize
            );
            const proximo = acao === "increase" ? atual + 1 : atual - 1;
            document.documentElement.style.fontSize = `${Math.min(20, Math.max(14, proximo))}px`;
        });
    });

    document.querySelectorAll("[data-toggle-contrast], [data-toggle-theme]").forEach((botao) => {
        const contraste = botao.hasAttribute("data-toggle-contrast");
        const classe = contraste ? "accessibility-high-contrast" : "accessibility-dark";
        const atualizarRotuloTema = (ativo) => {
            const rotulo = botao.querySelector("[data-theme-label]");
            const icone = botao.querySelector("[data-theme-icon]");
            if (rotulo) {
                rotulo.textContent = ativo ? "Modo claro" : "Modo escuro";
            }
            if (icone) {
                icone.className = ativo ? "bi bi-sun" : "bi bi-moon";
            }
        };
        const temaAtivo = document.body.classList.contains(classe);
        botao.setAttribute(
            "aria-pressed",
            String(temaAtivo)
        );
        if (!contraste) atualizarRotuloTema(temaAtivo);
        botao.addEventListener("click", () => {
            const ativo = document.body.classList.toggle(classe);
            botao.setAttribute("aria-pressed", String(ativo));
            if (!contraste) {
                if (ativo) {
                    localStorage.setItem("caminharte.modoEscuro", "ativo");
                } else {
                    localStorage.removeItem("caminharte.modoEscuro");
                }
                atualizarLogos();
                atualizarRotuloTema(ativo);
            }
        });
    });

    const modalEvento = document.getElementById("modalEvento");
    if (
        modalEvento
        && modalEvento.dataset.openOnLoad === "true"
        && window.bootstrap
        && window.bootstrap.Modal
    ) {
        window.bootstrap.Modal.getOrCreateInstance(modalEvento).show();
    }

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
