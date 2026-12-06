# **CDU010. Consultar quantidade de inscritos**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador consulte o total de participantes inscritos em um evento.
- **Pré-condição**: O organizador deverá estar autenticado e o evento deverá estar cadastrado.
- **Pós-Condição**: A quantidade de inscrições válidas será apresentada ao organizador.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa o painel administrativo. |  |
| 2 - O organizador seleciona um evento. |  |
| 3 - O organizador solicita a consulta da quantidade de inscritos. |  |
|  | 4 - O sistema contabiliza as inscrições válidas vinculadas ao evento. |
|  | 5 - O sistema apresenta a quantidade de participantes inscritos. |
| 6 - O organizador visualiza a quantidade apresentada. |  |

## **Fluxo Alternativo I - Evento sem inscrições**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 3.1 - O organizador solicita a quantidade de inscritos de um evento sem inscrições. |  |
|  | 4.1 - O sistema identifica que não existem inscrições válidas. |
|  | 5.1 - O sistema apresenta a quantidade igual a zero. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-010](../imgs/diagrama-atividades/CDU010/atividade-010.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
