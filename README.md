# CaminArte

<img src="static/img/MarcaCaminharteHorizontal.svg" width="320" height="89" alt="Logo do CaminhArte" />

Sistema web para gerenciamento dos eventos do projeto de extensão **CaminArte**,
que promove visitas a locais urbanos pouco explorados de Natal/RN.

O sistema permite que administradores cadastrem, editem e cancelem eventos e
acompanhem as inscrições, enquanto participantes consultam a agenda e realizam
suas inscrições sem precisar criar conta.

## Funcionalidades

- Página inicial com a agenda de eventos e indicadores do projeto
- Listagem e detalhes dos eventos disponíveis
- Inscrição pública em eventos, com validação de vagas, prazo e duplicidade
- Autenticação do administrador, com acesso restrito à gestão de eventos
- Painel administrativo com indicadores, eventos e inscrições
- Cadastro, edição e cancelamento de eventos
- Lista de participantes por evento e quantidade de inscritos
- Remoção de inscrições com liberação automática da vaga
- Interface responsiva com identidade visual azul, amarelo e branco

## Tecnologias

- **Python** e **Django** (monolito)
- **HTML**, **CSS**, **JavaScript**
- **Bootstrap 5** e **Bootstrap Icons** (framework CSS)
- **SQLite** (banco de dados de desenvolvimento)
- **Pillow** (upload de imagens dos eventos)

## Arquitetura

O projeto segue a organização em **Models**, **Views**, **Services** e
**Templates**, conforme a [orientação do projeto](doc/projeto/orientacao.md).
As views apenas recebem a requisição e devolvem a resposta; toda regra de
negócio e acesso ao banco passa pela camada de **services**.

```text
CaminhArte/
├── caminharte/            # Configurações do projeto
├── core/                  # Página inicial
├── usuarios/              # Administradores e autenticação
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   └── forms.py
├── eventos/               # Eventos, participantes e inscrições
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── forms.py
│   └── management/commands/seed_dados.py
├── templates/             # Templates globais (área pública e painel)
├── static/                # CSS, JavaScript e imagens
├── manage.py
└── requirements.txt
```

## Como executar

### 1. Criar o ambiente virtual e instalar as dependências

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Alternativa com [uv](https://docs.astral.sh/uv/):
> ```bash
> uv venv
> uv pip install -r requirements.txt
> # use "uv run python" no lugar de "python" nos comandos abaixo
> ```

### 2. Aplicar as migrações

```bash
python manage.py migrate
```

### 3. Popular com dados de demonstração (opcional)

```bash
python manage.py seed_dados
```

O comando cria o administrador de acesso e alguns eventos com inscrições:

```text
E-mail: organizador@caminharte.com
Senha:  caminharte123
```

Para recriar os dados do zero:

```bash
python manage.py seed_dados --limpar
```

### 4. Executar o servidor

```bash
python manage.py runserver
```

Acesse:

- Site público: <http://127.0.0.1:8000/>
- Painel administrativo: <http://127.0.0.1:8000/painel/login/>
- Administração do Django: <http://127.0.0.1:8000/admin/>

O acesso ao painel é exclusivo para contas com permissão de administrador
(`is_staff`). Não há cadastro público de contas: novos administradores devem ser
criados pela administração do Django.

## Testes

```bash
python manage.py test
```

Os testes cobrem as regras de negócio dos services (cadastro, vagas,
duplicidade, cancelamento e remoção de inscrição) e os principais fluxos das
views públicas e administrativas.

## Variáveis de ambiente

| Variável | Padrão | Descrição |
| -------- | ------ | --------- |
| `DJANGO_SECRET_KEY` | chave de desenvolvimento | Chave secreta do Django |
| `DJANGO_DEBUG` | `1` | `0` desativa o modo de depuração |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1,...` | Hosts permitidos, separados por vírgula |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | vazio | Origens confiáveis para CSRF |

Em produção, sempre defina `DJANGO_DEBUG=0`, uma `DJANGO_SECRET_KEY` segura e
os hosts/origens corretos.

## Documentação

- [Documentação geral do projeto](doc/documentacao.md)
- [Documento de visão](doc/visao/doc-visao.md)
- [Casos de uso](doc/cdu/cdu.md)
- [Modelo de domínio](doc/dominio/dominio.md)
- [Modelo de dados](doc/bd/bd.md)
- [Orientação de implementação Django](doc/projeto/orientacao.md)
