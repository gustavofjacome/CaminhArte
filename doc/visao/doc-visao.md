# Documento de Visão

## Histórico de Revisões

| Data | Versão | Descrição | Autores |
| :---: | :---: | :---: | :---: |
| 06/12/2026 | 1.0 | Versão inicial | Gustavo Jácome |

## 1. Objetivo do projeto

O objetivo do projeto é desenvolver um sistema web para auxiliar no gerenciamento dos eventos promovidos pelo projeto de extensão CaminArte, que realiza visitas a locais urbanos pouco explorados na cidade de Natal/RN.

O sistema permitirá que os organizadores cadastrem eventos, acompanhem a quantidade de participantes inscritos e gerenciem as informações das visitas. Além disso, os participantes poderão visualizar os eventos disponíveis e realizar suas inscrições de forma simples e acessível.

## 2. Descrição do problema

| | |
| --- | --- |
| **Problema** | O gerenciamento das inscrições e dos eventos do CaminArte é realizado por meio do SUAP, o que pode dificultar o acompanhamento das inscrições e a organização das visitas. |
| **Afeta** | Os organizadores do projeto CaminArte e as pessoas interessadas em participar das visitas. |
| **Impacta** | A organização dos eventos, o controle de participantes inscritos e o acompanhamento da quantidade de pessoas interessadas nas atividades. |
| **Solução** | Desenvolver um sistema web específico para o CaminArte, permitindo o gerenciamento dos eventos e das inscrições, além do acompanhamento da quantidade de participantes. |

## 3. Descrição dos usuários

| Nome | Descrição | Responsabilidade |
| --- | --- | --- |
| Organizador | Integrante responsável pela administração dos eventos do CaminArte. | Cadastrar, editar e cancelar eventos, além de acompanhar as inscrições e visualizar os participantes. |
| Participante | Pessoa interessada em participar das visitas promovidas pelo CaminArte. | Consultar os eventos disponíveis e realizar inscrições por meio do sistema. |

## 4. Descrição do ambiente dos usuários

Os usuários utilizarão o sistema por meio de navegadores web, em computadores, notebooks, tablets ou smartphones com acesso à internet. Os organizadores utilizarão o sistema para administrar os eventos e acompanhar as inscrições, enquanto os participantes poderão acessar a plataforma para consultar as visitas disponíveis e realizar suas inscrições, sem necessidade de autenticação.

## 5. Principais necessidades dos usuários

Os organizadores do CaminArte necessitam de uma ferramenta que facilite o gerenciamento dos eventos, permitindo o cadastro das visitas, o controle da quantidade de participantes inscritos e a consulta à lista de pessoas que participarão de cada atividade.

Os participantes necessitam de uma plataforma simples e acessível, na qual possam visualizar os eventos disponíveis, consultar suas informações e realizar inscrições de maneira rápida e intuitiva.

## 6. Alternativas concorrentes

Atualmente, o SUAP é utilizado pelo projeto CaminArte para auxiliar no gerenciamento das inscrições dos participantes. Além disso, ferramentas como formulários online e planilhas eletrônicas podem ser utilizadas para organizar informações sobre os eventos e seus inscritos.

Entretanto, essas alternativas não são específicas para as necessidades do projeto. Dessa forma, o sistema proposto busca oferecer uma solução centralizada e direcionada ao gerenciamento das visitas promovidas pelo CaminArte.

## 7. Visão geral do produto

O sistema CaminArte será uma aplicação web destinada ao gerenciamento dos eventos promovidos pelo projeto de extensão. A plataforma permitirá que os organizadores realizem o cadastro, a edição e o cancelamento de eventos, além de acompanhar as inscrições e visualizar a lista de participantes.

Os participantes poderão consultar os eventos disponíveis, visualizar suas informações e realizar inscrições por meio de um formulário, sem a necessidade de criar uma conta.

O sistema contará com dois tipos de usuários: organizadores, que terão acesso às funcionalidades administrativas mediante autenticação, e participantes, que poderão acessar as funcionalidades públicas da plataforma.

## 8. Requisitos funcionais

| Código | Nome | Descrição | Prioridade |
| :---: | :---: | :---: | :---: |
| F01 | Autenticação do organizador | O sistema deverá permitir que os organizadores realizem login para acessar as funcionalidades administrativas. ([CDU-004](../cdu/cdu-004/detalhamento-004.md)) | Alta |
| F02 | Cadastro de eventos | O sistema deverá permitir que os organizadores cadastrem eventos, informando título, descrição, local, data, horário e quantidade de vagas. ([CDU-005](../cdu/cdu-005/detalhamento-005.md)) | Alta |
| F03 | Edição de eventos | O sistema deverá permitir que os organizadores editem as informações dos eventos cadastrados. ([CDU-007](../cdu/cdu-007/detalhamento-007.md)) | Alta |
| F04 | Cancelamento de eventos | O sistema deverá permitir que os organizadores cancelem eventos cadastrados. ([CDU-008](../cdu/cdu-008/detalhamento-008.md)) | Alta |
| F05 | Listagem de eventos | O sistema deverá permitir que os participantes visualizem os eventos disponíveis para inscrição. ([CDU-001](../cdu/cdu-001/detalhamento-001.md)) | Alta |
| F06 | Detalhes do evento | O sistema deverá permitir que os participantes consultem as informações detalhadas de cada evento. ([CDU-002](../cdu/cdu-002/detalhamento-002.md)) | Alta |
| F07 | Inscrição em eventos | O sistema deverá permitir que os participantes realizem inscrições nos eventos por meio de um formulário. ([CDU-003](../cdu/cdu-003/detalhamento-003.md)) | Alta |
| F08 | Listagem de participantes | O sistema deverá permitir que os organizadores visualizem a lista de participantes inscritos em cada evento. ([CDU-009](../cdu/cdu-009/detalhamento-009.md)) | Alta |
| F09 | Controle de inscritos | O sistema deverá permitir que os organizadores acompanhem a quantidade de participantes inscritos em cada evento. ([CDU-010](../cdu/cdu-010/detalhamento-010.md)) | Alta |
| F10 | Controle de vagas | O sistema deverá exibir a quantidade de vagas disponíveis para cada evento. ([CDU-002](../cdu/cdu-002/detalhamento-002.md), [CDU-003](../cdu/cdu-003/detalhamento-003.md)) | Alta |
| F11 | Remoção de inscrições | O sistema deverá permitir que os organizadores removam inscrições de participantes. ([CDU-012](../cdu/cdu-012/detalhamento-012.md)) | Média |

## 9. Requisitos não-funcionais

| Código | Nome | Descrição | Categoria | Classificação |
| :---: | :---: | :---: | :---: | :---: |
| NF01 | Usabilidade | O sistema deverá possuir uma interface simples e intuitiva, facilitando a utilização por organizadores e participantes. | Usabilidade | Obrigatório |
| NF02 | Responsividade | O sistema deverá adaptar sua interface para computadores, tablets e smartphones. | Usabilidade | Obrigatório |
| NF03 | Segurança | O sistema deverá exigir autenticação para o acesso às funcionalidades administrativas. | Segurança | Obrigatório |
| NF04 | Controle de acesso | O sistema deverá restringir as funcionalidades administrativas aos organizadores autorizados. | Segurança | Obrigatório |
| NF05 | Persistência de dados | O sistema deverá armazenar os dados dos eventos e das inscrições em um banco de dados. | Confiabilidade | Obrigatório |
| NF06 | Desempenho | O sistema deverá apresentar tempo de resposta adequado durante consultas e inscrições. | Desempenho | Obrigatório |
| NF07 | Compatibilidade | O sistema deverá funcionar nos principais navegadores web modernos. | Compatibilidade | Obrigatório |
| NF08 | Privacidade | O sistema deverá proteger os dados pessoais dos participantes, respeitando a Lei Geral de Proteção de Dados (LGPD). | Privacidade | Obrigatório |
## Documentos relacionados

- [Modelo de Casos de Uso](../cdu/cdu.md)
- [Modelo de Domínio](../dominio/dominio.md)
- [Protótipos de interface](../prototipos/prototipos.md)
- [Documentação geral](../documentacao.md)
