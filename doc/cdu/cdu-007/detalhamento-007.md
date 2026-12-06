# **CDU007. Editar evento**

- **Ator principal**: Organizador
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o organizador altere as informações de um evento cadastrado.
- **Pré-condição**: O organizador deverá estar autenticado e o evento deverá estar cadastrado.
- **Pós-Condição**: As informações do evento serão atualizadas no sistema.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O organizador consulta os eventos cadastrados. |  |
| 2 - O organizador seleciona o evento que deseja editar. |  |
|  | 3 - O sistema apresenta os dados atuais do evento. |
| 4 - O organizador altera as informações desejadas. |  |
| 5 - O organizador confirma a edição. |  |
|  | 6 - O sistema valida os dados informados. |
|  | 7 - O sistema atualiza o evento. |
|  | 8 - O sistema informa que o evento foi atualizado com sucesso. |

## **Fluxo Alternativo I - Dados inválidos ou incompletos**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 4.1 - O organizador informa dados inválidos ou deixa campos obrigatórios vazios. |  |
| 5.1 - O organizador confirma a edição. |  |
|  | 6.1 - O sistema informa os dados que precisam ser corrigidos. |
| 6.2 - O organizador corrige as informações. |  |
|  | 6.3 - O sistema retoma o fluxo principal na validação dos dados. |

## **Fluxo Alternativo II - Organizador desiste da edição**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 5.1 - O organizador cancela a operação de edição. |  |
|  | 5.2 - O sistema descarta as alterações e mantém os dados anteriores. |



## Diagrama de Atividade

![Diagrama de atividade do CDU-007](../imgs/diagrama-atividades/CDU007/atividade-007.png)

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*


---

[← Voltar para o modelo de casos de uso](../cdu.md)
