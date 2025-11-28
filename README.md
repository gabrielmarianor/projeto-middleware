# Middleware Web Service com Criptografia e Integração Legada

Este projeto implementa um Middleware RESTful que atua como intermediário entre clientes modernos (JSON) e um sistema legado simulado (XML), garantindo segurança através de criptografia AES.

## 📋 Descrição do Projeto
O sistema recebe requisições JSON, converte para XML, criptografa dados sensíveis (como CPF) e encaminha para um sistema legado. A resposta faz o caminho inverso, descriptografando os dados antes de entregar o JSON ao cliente.

[cite_start]**Tecnologias Utilizadas:** [cite: 73]
* **Linguagem:** Python 3.9
* **Framework Web:** Flask
* **Criptografia:** PyCryptodome (AES-256 CBC)
* **Containerização:** Docker

## [cite_start]🚀 Como Executar [cite: 75]

### Opção 1: Via Docker (Recomendado)
1. Certifique-se de ter o Docker instalado.
2. Na raiz do projeto, construa a imagem:
   ```bash
   docker build -t middleware-xml .
   ```
3. Rode o contêiner:
   ```bash
   docker run -p 5000:5000 middleware-xml
   ```

### Opção 2: Localmente
1. Instale as dependências: `pip install -r requirements.txt`
2. Execute: `python app.py`

## [cite_start]🔐 Segurança e Criptografia [cite: 55]
* **Algoritmo:** Utilizamos AES (Advanced Encryption Standard) em modo CBC (Cipher Block Chaining).
* **Chaves:** A chave e o vetor de inicialização (IV) estão definidos em `crypto_utils.py` (para fins acadêmicos). Em produção, seriam variáveis de ambiente.
* **Dados Protegidos:** O campo `cpf` é criptografado antes de entrar no XML do sistema legado.
* [cite_start]**Autenticação:** As rotas exigem o header `Authorization: Bearer token-secreto-123`[cite: 62].
* [cite_start]**HTTPS:** Em produção, o Flask seria servido atrás de um Nginx com certificados SSL/TLS configurados na porta 443[cite: 61].

## [cite_start]📡 Exemplos de Chamadas (Endpoints) [cite: 76]

### 1. Cadastrar Cliente (POST)
**URL:** `http://localhost:5000/api/clientes`
**Header:** `Authorization: Bearer token-secreto-123`
**Body (JSON):**
```json
{
  "nome": "João Silva",
  "email": "joao@email.com",
  "cpf": "123.456.789-00"
}
```

### 2. Consultar Cliente (GET)
**URL:** `http://localhost:5000/api/clientes/999`
**Header:** `Authorization: Bearer token-secreto-123`

## [cite_start]📄 Exemplos de XML (Interno) [cite: 77]

**Requisição ao Legado (Cadastro):**
```xml
<CadastroCliente>
    <nome>João Silva</nome>
    <email>joao@email.com</email>
    <cpf>ZtH8... (dados encriptados)</cpf>
</CadastroCliente>
```

**Resposta do Legado (Consulta):**
```xml
<RespostaConsulta>
    <id>999</id>
    <nome>Fulano de Tal</nome>
    <email>fulano@teste.com</email>
    <cpf_secreto>AbC1... (dados encriptados)</cpf_secreto>
</RespostaConsulta>
```