# **CDU004. Realizar login**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador se autentique para acessar as funcionalidades administrativas.
- **Pré-condição**: O organizador deverá possuir uma conta cadastrada.
- **Pós-Condição**: O organizador estará autenticado e poderá acessar as funcionalidades administrativas.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa a página de login. |  |
|  | 2 - O sistema apresenta o formulário de autenticação. |
| 3 - O organizador informa e-mail e senha. |  |
| 4 - O organizador solicita o login. |  |
|  | 5 - O sistema valida as credenciais. |
|  | 6 - O sistema autentica o organizador e apresenta o painel administrativo. |

## **Fluxo Alternativo I - Credenciais inválidas**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 3.1 - O organizador informa credenciais inválidas. |  |
| 4.1 - O organizador solicita o login. |  |
|  | 5.1 - O sistema identifica que as credenciais são inválidas. |
|  | 5.2 - O sistema informa que o e-mail ou a senha estão incorretos e permite nova tentativa. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-004](../imgs/diagrama-atividades/CDU004/atividade-004.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
