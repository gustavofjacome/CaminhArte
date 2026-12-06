# **CDU005. Cadastrar evento**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador cadastre um novo evento do CaminArte.
- **Pré-condição**: O organizador deverá estar autenticado no sistema.
- **Pós-Condição**: O novo evento será registrado e poderá ser consultado no sistema.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa a área de eventos. |  |
| 2 - O organizador seleciona a opção de cadastrar evento. |  |
|  | 3 - O sistema apresenta o formulário de cadastro. |
| 4 - O organizador informa título, descrição, local, data, horário e quantidade máxima de vagas. |  |
| 5 - O organizador confirma o cadastro. |  |
|  | 6 - O sistema valida os dados informados. |
|  | 7 - O sistema registra o evento. |
|  | 8 - O sistema informa que o evento foi cadastrado com sucesso. |

## **Fluxo Alternativo I - Dados obrigatórios inválidos ou incompletos**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 4.1 - O organizador deixa de preencher um dado obrigatório ou informa um valor inválido. |  |
| 5.1 - O organizador confirma o cadastro. |  |
|  | 6.1 - O sistema informa os campos que precisam ser corrigidos. |
| 6.2 - O organizador corrige os dados. |  |
|  | 6.3 - O sistema retoma o fluxo principal na validação. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-005](../imgs/diagrama-atividades/CDU005/atividade-005.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
