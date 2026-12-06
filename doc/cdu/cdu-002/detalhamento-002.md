# **CDU002. Consultar os detalhes de um evento**

- **Ator principal**: Participante
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o participante consulte as informações detalhadas de um evento.
- **Pré-condição**: O evento deverá estar cadastrado no sistema.
- **Pós-Condição**: Os detalhes do evento serão apresentados ao participante.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O participante acessa a lista de eventos. |  |
| 2 - O participante seleciona um evento. |  |
|  | 3 - O sistema recupera as informações do evento selecionado. |
|  | 4 - O sistema apresenta título, descrição, local, data, horário e vagas disponíveis. |
| 5 - O participante consulta os detalhes apresentados. |  |

## **Fluxo Alternativo I - Evento não encontrado ou indisponível**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 2.1 - O participante seleciona um evento que não está mais disponível. |  |
|  | 2.2 - O sistema informa que o evento não foi encontrado ou não está disponível. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-002](../imgs/diagrama-atividades/CDU002/atividade-002.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
