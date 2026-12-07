# Desenvolvido por: Mel Isis Costa Silva

# Biblioteca API

API REST em Python, Flask e SQLite para gerenciar autores, livros e usuários autenticados por JWT.

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

A API estará disponível em `https://github.com/mihoneybee/biblioteca_api`.

## Autenticação

Envie o token em todas as operações administrativas:

```http
Authorization: Bearer SEU_TOKEN
```

### Exemplos

```json
POST /cadastro
{"nome":"Administrador","email":"admin@biblioteca.com","senha":"123456","perfil":"administrador"}

POST /login
{"email":"admin@biblioteca.com","senha":"123456"}

POST /autores
{"nome":"Machado de Assis","nacionalidade":"Brasileira"}

POST /livros
{"titulo":"Dom Casmurro","ano":1899,"autor_id":1}
```

## Endpoints

- `GET /` - estado da API
- `GET|POST /autores`
- `GET|PUT|DELETE /autores/<id>`
- `GET|POST /livros`
- `GET|PUT|DELETE /livros/<id>`
- `POST /cadastro`
- `POST /login`
- `GET /perfil`
