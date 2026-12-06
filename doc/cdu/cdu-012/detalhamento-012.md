# **CDU012. Remover inscrição de participante**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador remova a inscrição de um participante em um evento.
- **Pré-condição**: O organizador deverá estar autenticado e a inscrição deverá estar cadastrada.
- **Pós-Condição**: A inscrição selecionada será removida e a quantidade de vagas disponíveis será atualizada.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador consulta as inscrições. |  |
| 2 - O organizador seleciona a inscrição que deseja remover. |  |
|  | 3 - O sistema apresenta os dados da inscrição selecionada. |
| 4 - O organizador solicita a remoção da inscrição. |  |
|  | 5 - O sistema solicita a confirmação da remoção. |
| 6 - O organizador confirma a remoção. |  |
|  | 7 - O sistema remove a inscrição selecionada. |
|  | 8 - O sistema atualiza a quantidade de vagas disponíveis para o evento. |
|  | 9 - O sistema informa que a inscrição foi removida com sucesso. |

## **Fluxo Alternativo I - Organizador desiste da remoção**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 6.1 - O organizador desiste da remoção. |  |
|  | 6.2 - O sistema mantém a inscrição registrada. |

## **Fluxo Alternativo II - Inscrição não encontrada**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 2.1 - O organizador seleciona uma inscrição que não está mais disponível. |  |
|  | 3.1 - O sistema informa que a inscrição não foi encontrada e atualiza a listagem. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-012](../imgs/diagrama-atividades/CDU012/atividade-012.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
