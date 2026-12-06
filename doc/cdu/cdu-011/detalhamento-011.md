# **CDU011. Consultar inscrições**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador consulte os registros de inscrição realizados nos eventos do CaminArte.
- **Pré-condição**: O organizador deverá estar autenticado no sistema.
- **Pós-Condição**: Os registros de inscrição serão apresentados ao organizador.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador acessa o painel administrativo. |  |
| 2 - O organizador seleciona a opção de consultar inscrições. |  |
|  | 3 - O sistema recupera os registros de inscrição cadastrados. |
|  | 4 - O sistema apresenta os registros, incluindo dados do participante e evento relacionado. |
| 5 - O organizador consulta os registros apresentados. |  |

## **Fluxo Alternativo I - Não existem inscrições cadastradas**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 2.1 - O organizador solicita a consulta das inscrições. |  |
|  | 3.1 - O sistema identifica que não existem inscrições cadastradas. |
|  | 3.2 - O sistema informa que não há inscrições registradas. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-011](../imgs/diagrama-atividades/CDU011/atividade-011.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
