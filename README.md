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

Para executar no seu computador, a API estará disponível em `http://127.0.0.1:5000`.

O endereço `https://github.com/mihoneybee/biblioteca_api` é o repositório do código no GitHub. Ele não executa o servidor Flask: abrir o repositório no navegador não inicia a API nem disponibiliza os endpoints.

Para tornar os endpoints públicos, a API precisa ser publicada em um serviço compatível com Python, como Render ou Railway. Depois do deploy, use a URL HTTPS fornecida pelo serviço como base das requisições no Thunder Client.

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



## Galeria
<img width="787" height="651" alt="image" src="https://github.com/user-attachments/assets/8edc3df4-a1be-4f25-b50a-0f4261e470a1" />
