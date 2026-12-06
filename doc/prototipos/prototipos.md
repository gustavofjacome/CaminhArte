# Protótipos de Interface com o Usuário

## Mapa do Site

```mermaid
flowchart TD
    A[Página inicial] --> B[Lista de eventos]
    B --> C[Detalhes do evento]
    C --> D[Formulário de inscrição]
    A --> E[Login do organizador]
    E --> F[Painel administrativo]
    F --> G[Cadastrar evento]
    F --> H[Consultar eventos cadastrados]
    H --> I[Editar evento]
    H --> J[Cancelar evento]
    H --> K[Visualizar participantes]
    F --> L[Consultar inscrições]
    L --> M[Remover inscrição]
```

## Telas sugeridas

- **Tela 1: Página inicial / listagem de eventos** (Participante)
- **Tela 2: Detalhes do evento** (Participante)
- **Tela 3: Formulário de inscrição** (Participante)
- **Tela 4: Login do organizador** (Organizador)
- **Tela 5: Painel administrativo / lista de eventos cadastrados** (Organizador)
- **Tela 6: Cadastro/edição de evento** (Organizador)
- **Tela 7: Lista de participantes/inscrições** (Organizador)

> Obs.: substituir pelas capturas/imagens dos protótipos (Figma ou HTML/CSS) quando disponíveis.

## Referências

- [Documento de visão](../visao/doc-visao.md)
- [Modelo de casos de uso](../cdu/cdu.md)
