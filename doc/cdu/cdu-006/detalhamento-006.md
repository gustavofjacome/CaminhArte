# **CDU006. Consultar eventos cadastrados**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador consulte os eventos cadastrados no sistema.
- **Pré-condição**: O organizador deverá estar autenticado no sistema.
- **Pós-Condição**: A lista de eventos cadastrados será apresentada ao organizador.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa o painel administrativo. |  |
| 2 - O organizador seleciona a opção de consultar eventos cadastrados. |  |
|  | 3 - O sistema recupera os eventos cadastrados. |
|  | 4 - O sistema apresenta a lista de eventos, incluindo informações principais e situação. |
| 5 - O organizador consulta a lista apresentada. |  |

## **Fluxo Alternativo I - Não existem eventos cadastrados**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 2.1 - O organizador solicita a consulta dos eventos. |  |
|  | 3.1 - O sistema identifica que não existem eventos cadastrados. |
|  | 3.2 - O sistema informa que não há eventos cadastrados. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-006](../imgs/diagrama-atividades/CDU006/atividade-006.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
