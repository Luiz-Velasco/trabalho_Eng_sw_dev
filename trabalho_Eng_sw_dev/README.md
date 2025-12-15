# Projeto Microsserviços FastAPI

Este projeto demonstra dois microsserviços simples em Python usando FastAPI, SQLite e Docker Compose.

## Serviços

- **customer_service**: CRUD de clientes
- **opportunity_service**: CRUD de oportunidades

## Como executar

1. Tenha Docker e Docker Compose instalados.
2. Na raiz do projeto, execute:

```
docker-compose up --build
```

- O serviço de clientes estará em http://localhost:8000/docs
- O serviço de oportunidades estará em http://localhost:8001/docs

## Testes

Para rodar os testes unitários de cada serviço:

```
docker-compose run customer_service pytest
```

```
docker-compose run opportunity_service pytest
```

## Observações

- Cada serviço usa SQLite local e expõe Swagger em `/docs`.
- Código didático, sem produção ou CI/CD.
