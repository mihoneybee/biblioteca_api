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



## Galeria de Testes
- `1. Cadastrar um autor.`
<img width="780" height="630" alt="image" src="https://github.com/user-attachments/assets/e6a94b2b-4611-4839-8e80-e019bfdb59ed" />

- `2. Consultar todos os autores.`
<img width="785" height="757" alt="image" src="https://github.com/user-attachments/assets/bf288a05-0a59-4c18-aa6c-6659c33dae83" />

- `3. Consultar um autor pelo identificador.`
<img width="781" height="657" alt="image" src="https://github.com/user-attachments/assets/68c89994-62e9-4def-b6be-92509e88635b" />

- `4. Atualizar um autor.`
<img width="782" height="743" alt="image" src="https://github.com/user-attachments/assets/8c79c12a-cfb7-4164-b10c-9e0b38ddef93" />

- `5. Excluir um autor.`
<img width="790" height="670" alt="image" src="https://github.com/user-attachments/assets/c10f11fb-d692-4f2a-a814-7893676cf383" />

- `7. Consultar livros com informações dos autores.`
<img width="790" height="762" alt="image" src="https://github.com/user-attachments/assets/121204e5-772d-4edd-abe3-5d7350959d66" />

- `8. Atualizar um livro.`
<img width="790" height="740" alt="image" src="https://github.com/user-attachments/assets/0f73d8eb-138d-4c90-88fc-101a1e7bc24a" />

- `9. Excluir um livro.`
<img width="778" height="657" alt="image" src="https://github.com/user-attachments/assets/2a979cb3-b44b-4a51-87eb-5200d151bb2f" />

- `10. Cadastrar um usuário.`
<img width="787" height="651" alt="image" src="https://github.com/user-attachments/assets/8edc3df4-a1be-4f25-b50a-0f4261e470a1" />

- `11. Realizar login e obter o JWT.`
<img width="791" height="756" alt="image" src="https://github.com/user-attachments/assets/74a9d678-dc2b-486a-9f71-fefc637aebd6" />
<img width="786" height="756" alt="image" src="https://github.com/user-attachments/assets/1bc22bfe-1219-45c2-b732-6f1ca6d1230b" />

- `12. Acessar /perfil com token válido.`
<img width="792" height="770" alt="image" src="https://github.com/user-attachments/assets/2d92f11e-69a5-4cfe-80af-be6e2378a60b" />

- `13. Tentar acessar /perfil sem token.`
<img width="783" height="672" alt="image" src="https://github.com/user-attachments/assets/e726189c-7e32-47e8-9720-7be50d1036c7" />

- `14. Tentar cadastrar um livro como usuário comum.`
<img width="795" height="750" alt="image" src="https://github.com/user-attachments/assets/3e532f4b-acb7-42c4-85b1-cdfc53ce579f" />
<img width="788" height="632" alt="image" src="https://github.com/user-attachments/assets/74a0a1e6-9bf4-4671-8777-22cf62569b02" />

- `15. Cadastrar um livro como administrador.`
<img width="773" height="767" alt="image" src="https://github.com/user-attachments/assets/84b60989-147c-466b-8716-73080789c30e" />

- `16. Tentar consultar um registro inexistente.`
<img width="813" height="630" alt="image" src="https://github.com/user-attachments/assets/6e80dfdb-b640-43c1-a527-4bedcc54d0f4" />
