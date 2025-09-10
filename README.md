# API de Cotação de Moedas

Esta é uma API REST desenvolvida em Python com Flask para fornecer cotações de moedas (Dólar e Euro).

## Arquitetura

O projeto segue princípios de **Clean Architecture** e **SOLID** para garantir um código desacoplado, escalável e de fácil manutenção.

- **`app.py`**: Ponto de entrada da aplicação Flask.
- **`app/`**: Contém o código-fonte da aplicação.
  - **`api/v1/`**: Camada de apresentação, responsável por definir os endpoints da API (Recursos) usando Flask-RESTX.
  - **`services/`**: Camada de serviço (lógica de negócio). Utiliza o padrão de projeto **Strategy** para obter as cotações de diferentes moedas. O `QuoteFactory` é responsável por selecionar a estratégia apropriada.
  - **`core/`**: Contém as interfaces e componentes centrais, como a classe base `QuoteStrategy`.
- **`tests/`**: Contém os testes unitários desenvolvidos com `pytest`.
- **`requirements.txt`**: Lista as dependências do projeto.

## Documentação da API (Swagger)

A documentação da API é gerada automaticamente no formato OpenAPI (Swagger UI) pelo Flask-RESTX. Para acessá-la, inicie o servidor e acesse a URL:

```
http://127.0.0.1:5000/api/v1/
```

## Como Executar

### Pré-requisitos

- Python 3.8+
- pip

### 1. Instalar Dependências

Clone o repositório e instale as dependências listadas no `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 2. Rodar o Servidor Localmente

Para iniciar o servidor Flask em modo de desenvolvimento, execute:

```bash
python main.py
```

O servidor estará disponível em `http://127.0.0.1:5000`.

### 3. Executar os Testes

Para rodar a suíte de testes automatizados, utilize o `pytest`:

```bash
pytest
```

## Endpoints

- `GET /api/v1/cotacao/dolar`: Retorna a cotação atual do Dólar.
- `GET /api/v1/cotacao/euro`: Retorna a cotação atual do Euro.
