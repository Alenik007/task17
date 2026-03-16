# Проект 17: ИИ-агент с интеграцией внешних API

ИИ-агент, оснащённый инструментами для получения погоды и новостей. Агент самостоятельно выбирает нужные инструменты и комбинирует данные из разных источников для формирования полного ответа.

## Возможности

- **Погода** — текущая погода в любом городе (WeatherAPI)
- **Новости** — поиск последних новостей по теме или региону (NewsAPI)
- **Комбинированные запросы** — агент вызывает оба API при необходимости

## Быстрый старт

```bash
# 1. Перейти в папку проекта
cd projectai17

# 2. Создать виртуальное окружение (Python 3.10–3.14)
python3 -m venv .venv

# 3. Активировать окружение
source .venv/bin/activate   # Linux/macOS
# или
.venv\Scripts\activate      # Windows (cmd)
# или
.venv\Scripts\Activate.ps1  # Windows (PowerShell)

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Настроить ключи (скопировать шаблон и вставить свои ключи)
cp .env.example .env
# Отредактируйте .env: OPENAI_API_KEY, WEATHERAPI_KEY, NEWSAPI_KEY

# 6. Запустить веб-приложение
streamlit run app.py
```

Откройте в браузере **http://localhost:8501** и задайте вопрос (например: «Какая погода в Москве?»).

## Требования

- Python 3.10+
- API-ключи: OpenAI, WeatherAPI, NewsAPI

## Установка

### 1. Виртуальное окружение

```bash
python3.10 -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate     # Windows
```

### 2. Зависимости

```bash
pip install -r requirements.txt
```

### 3. Настройка API-ключей

```bash
cp .env.example .env
```

Откройте `.env` и добавьте ключи:

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxx
WEATHERAPI_KEY=xxxxxxxxxxxxxxxxxxxxxxxx
NEWSAPI_KEY=xxxxxxxxxxxxxxxxxxxxxxxx
```

**Где получить ключи:**

- **OpenAI**: https://platform.openai.com/api-keys
- **WeatherAPI** (бесплатно, по ТЗ): https://www.weatherapi.com/signup.aspx
- **NewsAPI** (бесплатно для разработки): https://newsapi.org


## Запуск

### Веб-интерфейс (Streamlit)

```bash
# Убедитесь, что виртуальное окружение активировано
source .venv/bin/activate   # Linux/macOS
# или .venv\Scripts\activate  # Windows

streamlit run app.py
```

Откроется браузер на http://localhost:8501. Если не открылся — перейдите по ссылке вручную.

**Параметры запуска:**
- `streamlit run app.py --server.port 8502` — запуск на другом порту
- `streamlit run app.py --server.headless true` — без автоматического открытия браузера

### Демо (CLI, 5 запросов)

```bash
python demo.py
```

Запускает 5 тестовых запросов к агенту и выводит ответы в консоль.

### Проверка настройки

```bash
python -c "
from dotenv import load_dotenv
load_dotenv()
import os
keys = ['OPENAI_API_KEY', 'WEATHERAPI_KEY', 'NEWSAPI_KEY']
for k in keys:
    print(f'{k}: {\"✓\" if os.getenv(k) else \"✗ не задан\"}')
"
```

## Структура проекта

```
projectai17/
├── README.md           # Описание и инструкции по запуску
├── requirements.txt   # Зависимости Python
├── .env.example       # Шаблон переменных (скопировать в .env)
├── .env               # Ваши ключи (создать из .env.example, не коммитить)
├── .gitignore
├── tools.py            # Инструменты: погода (WeatherAPI), новости (NewsAPI)
├── agent.py            # ИИ-агент (LangGraph)
├── app.py              # Streamlit веб-интерфейс
└── demo.py             # Демонстрация (5 запросов)
```

## Примеры запросов

| Запрос | Инструменты |
|--------|-------------|
| Какая погода в Москве? | get_weather |
| Новости про искусственный интеллект | get_news |
| Погода в Алматы и новости о Казахстане | get_weather, get_news |
| Стоит ли ехать в Стамбул на этой неделе? | get_weather, get_news |

## Используемые API

- **WeatherAPI** — погода по названию города (поддерживает кириллицу). Бесплатно: 1M запросов/месяц.
- **NewsAPI** — поиск новостей по ключевым словам. Бесплатный план: 100 запросов/день.

## Устранение неполадок

| Проблема | Решение |
|----------|---------|
| `ModuleNotFoundError` | Активируйте venv: `source .venv/bin/activate` и выполните `pip install -r requirements.txt` |
| `OPENAI_API_KEY не найден` | Добавьте ключ в `.env`. Файл должен быть в корне projectai17 |
| Порт 8501 занят | Запустите с другим портом: `streamlit run app.py --server.port 8502` |
| Ошибка погоды/новостей | Проверьте WEATHERAPI_KEY и NEWSAPI_KEY в `.env` |

## Соответствие ТЗ

- [x] Инструмент погоды (WeatherAPI)
- [x] Инструмент новостей (NewsAPI)
- [x] ИИ-агент (LangGraph, function calling)
- [x] Комбинирование данных из обоих источников
- [x] Обработка ошибок (таймауты, недоступность API, валидация)
- [x] Веб-интерфейс (Streamlit)
- [x] Демо (5+ запросов)
