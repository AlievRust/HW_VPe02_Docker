# Flask Docker Test App (учебный проект)

Простое Flask-приложение для тестирования работы контейнера в Docker.

## Структура проекта

```
.
├── app.py                  # Flask-приложение (backend)
├── requirements.txt        # Зависимости Python
├── Dockerfile              # Образ backend
├── docker-compose.yml      # Оркестрация сервисов
├── frontend/
│   ├── Dockerfile          # Образ frontend (nginx)
│   ├── nginx.conf          # Конфиг nginx + proxy к backend
│   └── html/
│       └── index.html      # Веб-интерфейс
└── README.md
```

## Эндпоинты

| Маршрут            | Описание                              |
|--------------------|---------------------------------------|
| `/`                | Главная страница со списком маршрутов |
| `/health`          | Статус приложения (JSON)              |
| `/info`            | Информация о контейнере (JSON)        |
| `/multiply/<a>/<b>`| Произведение a * b (JSON)             |
| `/divide/<a>/<b>`  | Частное a / b (JSON), 400 при b=0     |

## Сборка и запуск

### Docker Compose (backend + frontend)

```bash
docker compose up --build
```

Откройте в браузере: `http://localhost:8080`

Frontend (nginx) проксирует запросы `/api/*` на backend внутри сети `app-net`:

```
браузер → nginx:80/api/health → flask-backend:5000/health
```

Остановить:

```bash
docker compose down
```

---

### Только backend (без compose)

#### 1. Собрать образ

```bash
docker build -t flask-docker-app .
```

#### 2. Запустить контейнер

```bash
docker run -d -p 5000:5000 --name flask-app flask-docker-app
```

#### 3. Проверить работу

```bash
curl http://localhost:5000/health
```

Или откройте в браузере: `http://localhost:5000`

#### 4. Остановить и удалить контейнер

```bash
docker stop flask-app
docker rm flask-app
```

## Переменные окружения

| Переменная | По умолчанию  | Описание          |
|------------|---------------|-------------------|
| `PORT`     | `5000`        | Порт приложения   |
| `APP_ENV`  | `production`  | Среда выполнения  |

Пример запуска с кастомными переменными:

```bash
docker run -d -p 8080:8080 -e PORT=8080 -e APP_ENV=staging --name flask-app flask-docker-app
```
