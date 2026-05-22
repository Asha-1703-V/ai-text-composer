[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-ready-blue)](https://docker.com)
[![Tests](https://img.shields.io/badge/tests-pytest-yellow)](https://pytest.org)

# DeepSeek Composer

Сервис генерации текста через DeepSeek API.

## Запуск

1. Скопируйте `.env.example` в `.env` и добавьте ваш DeepSeek API ключ.
2. Выполните:
```bash
docker-compose up --build
```
3. API

POST /api/v1/generate – генерация текста

GET /health – проверка статуса

Документация: http://localhost:8000/docs

## Тесты
```bash
docker-compose exec api pytest tests/
```

## Структура проекта
```
ai_text_composer/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── generate.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── deepseek_service.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── exceptions.py
│   │   └── logging.py
├── tests/
│   ├── __init__.py
│   └── test_api.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```