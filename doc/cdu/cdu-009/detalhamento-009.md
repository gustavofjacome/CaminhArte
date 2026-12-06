# **CDU009. Visualizar participantes inscritos**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador visualize os participantes inscritos em um evento específico.
- **Pré-condição**: O organizador deverá estar autenticado e o evento deverá estar cadastrado.
- **Pós-Condição**: A lista de participantes inscritos no evento será apresentada.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa o painel administrativo. |  |
| 2 - O organizador seleciona um evento. |  |
| 3 - O organizador solicita a visualização dos participantes inscritos. |  |
|  | 4 - O sistema consulta as inscrições vinculadas ao evento. |
|  | 5 - O sistema apresenta a lista de participantes inscritos. |
| 6 - O organizador visualiza os dados dos participantes. |  |

## **Fluxo Alternativo I - Evento sem participantes inscritos**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 3.1 - O organizador solicita a lista de participantes de um evento sem inscrições. |  |
|  | 4.1 - O sistema identifica que não existem inscrições vinculadas ao evento. |
|  | 4.2 - O sistema informa que o evento ainda não possui participantes inscritos. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-009](../imgs/diagrama-atividades/CDU009/atividade-009.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
