# API_PYTHON

# 📚 API de Livros

API REST simples feita com **Flask** para gerenciar uma coleção de livros, com operações completas de CRUD (Create, Read, Update, Delete).

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-black?logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

---

## 🚀 Sobre o projeto

Esse projeto foi criado como estudo prático de **APIs REST com Flask**, cobrindo os conceitos fundamentais de:

- Rotas dinâmicas (`<int:id>`)
- Métodos HTTP (`GET`, `POST`, `PUT`, `DELETE`)
- Manipulação de JSON (`request.get_json()`, `jsonify()`)
- Status codes HTTP corretos (`200`, `201`, `400`, `404`)
- Validação básica de dados de entrada

Os dados são armazenados **em memória** (uma lista Python), então eles são resetados sempre que o servidor reinicia. Ideal para aprendizado — o próximo passo natural seria migrar para um banco de dados como SQLite ou PostgreSQL.

---

## 🛠️ Tecnologias utilizadas

- [Python 3](https://www.python.org/)
- [Flask](https://flask.palletsprojects.com/)

---

## ⚙️ Como rodar o projeto

### Pré-requisitos

- Python 3 instalado
- pip

### Passo a passo

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/api-livros.git

# Entre na pasta do projeto
cd api-livros

# Crie um ambiente virtual (opcional, mas recomendado)
python -m venv venv

# Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instale as dependências
pip install flask

# Rode a aplicação
python app.py
```

O servidor vai subir em: **http://localhost:5000**

---

## 📖 Endpoints da API

### 1. Listar todos os livros

```http
GET /livros
```

**Resposta (200 OK):**

```json
[
  {
    "id": 1,
    "titulo": "O Senhor dos Anéis - A Sociedade do Anel",
    "autor": "J.R.R. Tolkein"
  },
  {
    "id": 2,
    "titulo": "Hábitos Atômicos",
    "autor": "James Clear"
  }
]
```

---

### 2. Buscar um livro por ID

```http
GET /livros/<id>
```

**Exemplo:**

```http
GET /livros/1
```

**Resposta (200 OK):**

```json
{
  "id": 1,
  "titulo": "O Senhor dos Anéis - A Sociedade do Anel",
  "autor": "J.R.R. Tolkein"
}
```

**Se não encontrar (404 Not Found):**

```json
{
  "mensagem": "Livro não encontrado"
}
```

---

### 3. Criar um novo livro

```http
POST /livros
```

**Corpo da requisição:**

```json
{
  "titulo": "O Hobbit",
  "autor": "J.R.R. Tolkein"
}
```

**Resposta (201 Created):**

```json
{
  "id": 11,
  "titulo": "O Hobbit",
  "autor": "J.R.R. Tolkein"
}
```

**Se faltar algum campo (400 Bad Request):**

```json
{
  "mensagem": "É necessário informar \"titulo\" e \"autor\""
}
```

---

### 4. Editar um livro existente

```http
PUT /livros/<id>
```

**Exemplo:**

```http
PUT /livros/3
```

**Corpo da requisição** (envie apenas os campos que quer atualizar):

```json
{
  "titulo": "Hábitos Atômicos - Edição Revisada"
}
```

**Resposta (200 OK):**

```json
{
  "id": 3,
  "titulo": "Hábitos Atômicos - Edição Revisada",
  "autor": "James Clear"
}
```

---

### 5. Excluir um livro

```http
DELETE /livros/<id>
```

**Exemplo:**

```http
DELETE /livros/5
```

**Resposta (200 OK):**

```json
{
  "mensagem": "Livro excluído com sucesso",
  "livro": {
    "id": 5,
    "titulo": "Clean Code",
    "autor": "Robert C. Martin"
  }
}
```

---

## 🧪 Testando a API

Como o navegador só faz requisições `GET` por padrão, use uma dessas opções para testar `POST`, `PUT` e `DELETE`:

### Opção 1: cURL

```bash
curl -X POST http://localhost:5000/livros -H "Content-Type: application/json" -d "{\"titulo\": \"O Hobbit\", \"autor\": \"J.R.R. Tolkein\"}"
```

### Opção 2: PowerShell (Windows)

```powershell
Invoke-RestMethod -Uri http://localhost:5000/livros -Method Post -ContentType "application/json" -Body '{"titulo": "O Hobbit", "autor": "J.R.R. Tolkein"}'
```

### Opção 3: Postman / Insomnia

Ferramentas gráficas dedicadas para testar APIs — recomendadas para quem quer uma experiência mais visual.

### Opção 4: Extensão REST Client (VSCode)

Permite criar arquivos `.http` com as requisições e executá-las direto do editor.

---

## 📌 Rotas resumidas

| Método   | Rota            | Descrição                     |
|----------|-----------------|--------------------------------|
| `GET`    | `/livros`       | Lista todos os livros          |
| `GET`    | `/livros/<id>`  | Busca um livro específico      |
| `POST`   | `/livros`       | Cria um novo livro             |
| `PUT`    | `/livros/<id>`  | Atualiza um livro existente    |
| `DELETE` | `/livros/<id>`  | Remove um livro                |

---

## 🔮 Próximos passos

- [ ] Persistência com banco de dados (SQLite / PostgreSQL)
- [ ] Paginação na listagem de livros
- [ ] Filtros de busca (por autor, por título)
- [ ] Documentação interativa com Swagger/OpenAPI
- [ ] Testes automatizados com `pytest`
- [ ] Deploy (Railway, Render ou Vercel)

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, estudar e modificar.

---

Feito com 💻 e ☕ como projeto de estudo de APIs REST com Flask.