# API com LLM do Kaggle Hub

Este projeto é uma API simples construída com **FastAPI** que serve como uma interface para um modelo de linguagem (LLM) hospedado no **Kaggle Hub**. O exemplo padrão utiliza o modelo [Gemma 2B-IT](https://www.google.com/search?q=https://www.kaggle.com/models/google/gemma/pyTorch/2b-it) do Google.

## Pré-requisitos

  - Python 3.8+
  - Conta no Kaggle e um token de API (`kaggle.json`)

## Instalação e Configuração

1.  **Clone o repositório:**

    ```bash
    git clone <url-do-seu-repositorio>
    cd <nome-do-repositorio>
    ```

2.  **Crie um ambiente virtual e ative-o:**

    ```bash
    # Linux/macOS
    python3 -m venv venv
    source venv/bin/activate

    # Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    Crie um arquivo `requirements.txt`:

    ```txt
    fastapi
    uvicorn
    python-multipart
    torch
    kagglehub
    transformers
    ```

    E instale com o pip:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure a Autenticação Kaggle:**
    Faça o download do seu token `kaggle.json` e coloque-o na pasta correta para que o Kaggle Hub o encontre automaticamente:

      - **Linux/macOS:** `~/.kaggle/kaggle.json`
      - **Windows:** `C:\Users\<Seu-Usuario>\.kaggle\kaggle.json`

## Como Executar

Com o ambiente virtual ativado, inicie o servidor da API com Uvicorn:

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

## Como Usar a API

### 1\. Documentação Interativa (Recomendado)

Acesse **[http://127.0.0.1:8000/docs](https://www.google.com/search?q=http://127.0.0.1:8000/docs)** no seu navegador para ver a documentação automática do Swagger UI, onde você pode testar os endpoints diretamente.

### 2\. Endpoint: `POST /generate`

Envia um prompt para o modelo e recebe o texto gerado.

  - **URL:** `/generate`

  - **Método:** `POST`

  - **Corpo da Requisição (JSON):**

    ```json
    {
      "prompt": "Escreva um poema sobre o espaço.",
      "max_length": 100
    }
    ```

  - **Exemplo com `curl`:**

    ```bash
    curl -X 'POST' \
      'http://127.0.0.1:8000/generate' \
      -H 'Content-Type: application/json' \
      -d '{
        "prompt": "Qual a capital do Brasil?",
        "max_length": 50
      }'
    ```