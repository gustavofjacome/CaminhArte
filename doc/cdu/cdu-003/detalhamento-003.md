# **CDU003. Realizar inscrição em um evento**

- **Ator principal**: Participante
- **Atores secundários**: Nenhum
- **Resumo**: Permitir que o participante realize sua inscrição em um evento do CaminArte, informando os dados solicitados.
- **Pré-condição**: O evento deverá estar com inscrições abertas e possuir vagas disponíveis.
- **Pós-Condição**: A inscrição do participante será registrada no sistema.

## **Fluxo Principal**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 1 - O participante acessa os detalhes de um evento. | |
| 2 - O participante seleciona a opção de inscrição. | |
| | 3 - O sistema apresenta o formulário de inscrição. |
| 4 - O participante informa os dados solicitados, como nome completo e e-mail. | |
| 5 - O participante confirma a inscrição. | |
| | 6 - O sistema valida os dados informados e verifica a disponibilidade de vagas. |
| | 7 - O sistema registra a inscrição do participante. |
| | 8 - O sistema apresenta uma mensagem de confirmação da inscrição. |

## **Fluxo Alternativo I - Dados obrigatórios não preenchidos**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 4.1 - O participante envia o formulário sem preencher todos os dados obrigatórios. | |
| | 4.2 - O sistema informa quais dados precisam ser preenchidos. |
| 4.3 - O participante corrige os dados e envia novamente o formulário. | |
| | 4.4 - O sistema retoma o fluxo principal a partir da validação dos dados. |

## **Fluxo Alternativo II - Evento sem vagas disponíveis**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 5.1 - O participante confirma a inscrição quando não há mais vagas. | |
| | 5.2 - O sistema informa que o evento está lotado e não registra a inscrição. |

## **Fluxo Alternativo III - Participante já inscrito**

| Ações do ator | Ações do sistema |
| :---: | :---: |
| 5.1 - O participante tenta realizar uma nova inscrição no mesmo evento. | |
| | 5.2 - O sistema identifica a inscrição existente e informa que não é possível realizar outra inscrição para o mesmo evento. |

> *Obs. as seções a seguir apenas serão utilizadas na segunda unidade do PDSWeb (segundo orientações do gerente do projeto).*

## **Diagrama de Interação (Sequência ou Comunicação)**

> *Substituir pela imagem correspondente...*

## **Diagrama de Classes de Projeto**

> *Substituir pela imagem contendo as classes (modelo, visão e templates) que implementam o respectivo CDU...*
