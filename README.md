# Exam Django API

## Структура проекта

- `api/` — основное приложение Django с моделями, сериализаторами, представлениями
  - `api/models.py` — модели Branch, Process, Deal
  - `api/serializers.py` — DRF сериализаторы
  - `api/views.py` — API представления (List/Retrieve)
  - `api/urls.py` — маршруты API
  - `api/admin.py` — регистрация моделей в админке
  - `api/management/commands/seed_test_data.py` — команда для создания тестовых данных
- `config/` — конфигурация проекта Django
- `Dockerfile` — описание контейнера Docker
- `docker-compose.yml` — оркестрация контейнеров
- `requirements.txt` — зависимости Python

## Быстрый старт

### Запуск с Docker Compose

```bash
docker-compose up
```

Сервер запустится на `http://localhost:8000`.

### Создание тестовых данных

```bash
docker-compose exec web python manage.py seed_test_data
```

### Доступ к админке

1. Создайте суперпользователя:
```bash
docker-compose exec web python manage.py createsuperuser
```

2. Перейдите на `http://localhost:8000/admin/`

## API Endpoints

Все endpoints начинаются с `/api/v1/`:

- **Филиалы**
  - `GET /api/v1/branches/` — список всех филиалов
  - `GET /api/v1/branches/<id>/` — детальный просмотр филиала

- **Процессы**
  - `GET /api/v1/processes/` — список процессов
  - `GET /api/v1/processes/?branch_id=1` — фильтр по филиалу
  - `GET /api/v1/processes/<id>/` — детальный просмотр процесса

- **Сделки**
  - `GET /api/v1/deals/` — список сделок
  - `GET /api/v1/deals/?process_id=1` — фильтр по процессу
  - `GET /api/v1/deals/<id>/` — детальный просмотр сделки

## Документация API

- Swagger UI: `http://localhost:8000/api/v1/swagger/`
- Redoc: `http://localhost:8000/api/v1/redoc/`

## Модели

### Branch (Филиал)
- `name` — название филиала
- `address` — адрес филиала

### Process (Процесс)
- `name` — название процесса
- `branch` — ForeignKey на Branch

### Deal (Сделка)
- `title` — название сделки
- `amount` — сумма
- `created_at` — дата создания
- `process` — ForeignKey на Process
- `client` — ForeignKey на User

## Миграции

Миграции применяются автоматически при запуске контейнера.

Если нужно создать новую миграцию:
```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

## Остановка и удаление

```bash
# Остановить контейнер
docker-compose down

# Удалить контейнер и образ
docker-compose down -v
```
