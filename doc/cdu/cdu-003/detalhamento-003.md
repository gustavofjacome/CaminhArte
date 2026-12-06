# **CDU003. Realizar inscrição em um evento**

- **Ator principal**: Participante
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o participante se inscreva em um evento informando os dados solicitados.
- **Pré-condição**: O evento deverá estar com inscrições abertas e possuir vagas disponíveis.
- **Pós-Condição**: A inscrição do participante será registrada no sistema.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O participante acessa os detalhes de um evento. |  |
| 2 - O participante seleciona a opção de inscrição. |  |
|  | 3 - O sistema apresenta o formulário de inscrição. |
| 4 - O participante informa os dados pessoais solicitados. |  |
| 5 - O participante confirma a inscrição. |  |
|  | 6 - O sistema valida os dados e verifica a disponibilidade de vagas. |
|  | 7 - O sistema registra a inscrição. |
|  | 8 - O sistema informa que a inscrição foi realizada com sucesso. |

## **Fluxo Alternativo I - Dados obrigatórios não preenchidos**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 4.1 - O participante envia o formulário sem preencher todos os dados obrigatórios. |  |
|  | 4.2 - O sistema informa quais dados precisam ser preenchidos. |
| 4.3 - O participante corrige os dados e envia novamente o formulário. |  |
|  | 4.4 - O sistema retoma o fluxo principal na validação dos dados. |

## **Fluxo Alternativo II - Evento sem vagas disponíveis**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 5.1 - O participante confirma a inscrição quando não há vagas disponíveis. |  |
|  | 5.2 - O sistema informa que o evento está lotado e não registra a inscrição. |

## **Fluxo Alternativo III - Participante já inscrito**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 5.1 - O participante tenta se inscrever novamente no mesmo evento. |  |
|  | 5.2 - O sistema identifica a inscrição existente e informa que não é possível realizar outra inscrição para o mesmo evento. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-003](../imgs/diagrama-atividades/CDU003/atividade-003.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
