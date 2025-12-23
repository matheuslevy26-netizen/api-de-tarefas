# Tarefas API

API desenvolvida em **Python** utilizando **FastAPI**, com gerenciamento de dependências via **Poetry** e execução em contêineres com **Docker / Docker Compose** (compatível com Podman).

# Tecnologias utilizadas

- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Poetry
- Docker
- Docker Compose / Podman Compose

# Estrutura do projeto

tarefas/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── poetry.lock
├── .env
└── tarefas.db

# Pré-requisitos

Antes de começar, você precisa ter instalado:

- **Docker** + **Docker Compose**  
  ou
- **Podman** + **podman-compose**

Também é necessário ter o **Git** instalado.

# Clonando o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd tarefas
```
# Configuração do ambiente

Após clonar o repositório, é necessário configurar as variáveis de ambiente da aplicação.

# Criar o arquivo `.env`

Na raiz do projeto, crie um arquivo chamado `.env` e inclua as seguintes variáveis de ambiente:

DATABASE_URL="sqlite:///./tarefas.db"
USER="Eso"
SENHA="6633"

(Essa informação está aqui somente para a avaliação da atividade)

# Construindo e executando a aplicação

Para construir a imagem e iniciar os contêineres em segundo plano, execute:

```bash
docker-compose up --build -d
```

Ou, se estiver utilizando **Podman**:

```bash
podman-compose up --build -d
```

# Acessar a aplicação

Com os contêineres em execução, a API estará disponível em:

http://localhost:8000

Documentação interativa (Swagger):

http://localhost:8000/docs

# Parar a aplicação

Para parar e remover os contêineres em execução:

```bash
docker-compose down
```

Ou, utilizando **Podman**:

```bash
podman-compose down
```