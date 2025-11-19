# Book CRUD API (Flask)

Projeto exemplo: API REST simples para gerenciar uma entidade **Book** (CRUD).
Inclui:
- endpoints REST (POST/GET/PUT/PATCH/DELETE)
- persistência SQLite via SQLAlchemy
- instruções para rodar localmente e fazer deploy (Docker)
- instruções para subir para um repositório GitHub público

## Endpoints
- `GET /health` — checa status
- `POST /books` — cria livro (JSON body: title, author, published_year)
- `GET /books` — lista livros
- `GET /books/<id>` — obtém livro por id
- `PUT /books/<id>` — atualiza livro (substitui campos)
- `PATCH /books/<id>` — atualiza parcialmente
- `DELETE /books/<id>` — remove livro

## Rodando localmente
Recomendado criar um virtualenv:
```bash
python -m venv .venv
source .venv/bin/activate  # mac/linux
.venv\Scripts\activate    # windows (PowerShell)
pip install -r requirements.txt
python app.py
```
A API ficará disponível em `http://localhost:5000`.

## Testando com cURL
Criar:
```
curl -X POST http://localhost:5000/books -H "Content-Type: application/json" \
  -d '{"title":"1984","author":"George Orwell","published_year":1949}'
```
Listar:
```
curl http://localhost:5000/books
```
Atualizar:
```
curl -X PUT http://localhost:5000/books/1 -H "Content-Type: application/json" \
  -d '{"title":"1984 (updated)","author":"G. Orwell","published_year":1949}'
```
Deletar:
```
curl -X DELETE http://localhost:5000/books/1
```

## Docker (opcional)
Build + run:
```
docker build -t book-crud-api .
docker run -p 5000:5000 book-crud-api
```

## Como subir para o GitHub (passo-a-passo)
1. Crie um repositório público no GitHub (ex: `book-crud-api`).
2. No diretório do projeto:
```bash
git init
git add .
git commit -m "Initial commit: Flask Book CRUD API"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/book-crud-api.git
git push -u origin main
```
Substitua `YOUR_USERNAME` pelo seu usuário GitHub. Se quiser automatizar via GitHub CLI:
```bash
gh repo create YOUR_USERNAME/book-crud-api --public --source=. --remote=origin --push
```

## Nota sobre entrega
Eu não tenho permissão para criar o repositório no seu GitHub diretamente. 
Baixe este projeto, siga os passos acima e cole aqui o link do repositório quando subir; eu verifico e dou feedback.
