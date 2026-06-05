# Locust Load Tests - Weather API

Нагрузочное тестирование REST API OpenWeatherMap с помощью Locust.
Реализованы сценарии нормальной нагрузки и стресс-теста с анализом метрик производительности.

---

## Что тестируется

| Сценарий | Описание |
|---|---|
| Нормальная нагрузка | 10-50 виртуальных пользователей с паузами 1-3 секунды |
| Стресс-тест | 100+ пользователей без пауз — поиск точки отказа |
| Разные эндпоинты | Текущая погода, прогноз на 5 дней, запрос по координатам |

Запросы взвешены: погода по городу — самый частый сценарий (вес 3), прогноз (вес 2), по координатам (вес 1).

---

## Собираемые метрики

- RPS (Requests Per Second) - пропускная способность
- Average response time - средняя задержка
- p50, p95, p99 - процентили задержек
- Failure rate - процент ошибок под нагрузкой

---

## Структура проекта

```
locust-tests/
├── locustfile.py        # Основной сценарий — нормальная нагрузка
├── stress_test.py       # Стресс-тест без пауз
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Запуск

Установи зависимости:
```bash
pip install -r requirements.txt
```

Добавь API-ключ (бесплатно на openweathermap.org):
```bash
set OWM_API_KEY=твой_ключ_здесь
```

Запуск с веб-интерфейсом:
```bash
locust -f locustfile.example.py --host=https://api.openweathermap.org
```

Открой http://localhost:8089, задай количество пользователей и скорость нарастания, нажми Start.

Запуск headless с HTML-отчётом:
```bash
locust -f locustfile.example.py --host=https://api.openweathermap.org --users 50 --spawn-rate 5 --run-time 1m --headless --html report.html
```

Стресс-тест:
```bash
locust -f stress_test.example.py --host=https://api.openweathermap.org --users 100 --spawn-rate 10 --run-time 30s --headless --html stress_report.html
```

---

## Стек

| Технология | Применение |
|---|---|
| Python 3.12 | Основной язык |
| Locust 2.31 | Фреймворк нагрузочного тестирования |
| HttpUser | Класс виртуального пользователя |
| @task | Декоратор сценариев нагрузки |
| wait_time | Управление частотой запросов |

---

## Требования

- Python 3.10+
- Бесплатный API-ключ OpenWeatherMap
