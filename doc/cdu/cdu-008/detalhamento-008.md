# **CDU008. Cancelar evento**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador cancele um evento cadastrado.
- **Pré-condição**: O organizador deverá estar autenticado e o evento deverá estar cadastrado.
- **Pós-Condição**: O evento será marcado como cancelado e não poderá receber novas inscrições.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador consulta os eventos cadastrados. |  |
| 2 - O organizador seleciona o evento que deseja cancelar. |  |
|  | 3 - O sistema apresenta os dados do evento selecionado. |
| 4 - O organizador solicita o cancelamento do evento. |  |
|  | 5 - O sistema solicita a confirmação do cancelamento. |
| 6 - O organizador confirma o cancelamento. |  |
|  | 7 - O sistema altera a situação do evento para cancelado. |
|  | 8 - O sistema informa que o evento foi cancelado com sucesso. |

## **Fluxo Alternativo I - Organizador desiste do cancelamento**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 6.1 - O organizador desiste de cancelar o evento. |  |
|  | 6.2 - O sistema mantém o evento sem alterações. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-008](../imgs/diagrama-atividades/CDU008/atividade-008.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
