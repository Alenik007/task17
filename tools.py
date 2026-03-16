"""
Инструменты для ИИ-агента: погода и новости.

Интеграция с WeatherAPI и NewsAPI (по ТЗ: OpenWeatherMap/WeatherAPI/Tomorrow.io, NewsAPI/GNews/Currents).
"""

import os

import requests
from langchain_core.tools import tool

# Таймаут для HTTP-запросов (секунды)
REQUEST_TIMEOUT = 10


def _get_weather_api_key() -> str | None:
    """Возвращает ключ WeatherAPI из переменных окружения."""
    return os.getenv("WEATHERAPI_KEY")


def _get_news_api_key() -> str | None:
    """Возвращает ключ NewsAPI из переменных окружения."""
    return os.getenv("NEWSAPI_KEY")


@tool
def get_weather(city: str) -> str:
    """Получить текущую погоду в указанном городе.

    Используйте этот инструмент, когда пользователь спрашивает о погоде,
    температуре, условиях в конкретном городе или регионе.
    Аргумент city — название города на любом языке (например: Москва, London, Усть-Каменогорск).
    """
    api_key = _get_weather_api_key()
    if not api_key:
        return "Ошибка: API-ключ WeatherAPI не настроен. Добавьте WEATHERAPI_KEY в .env"

    city = (city or "").strip()
    if not city:
        return "Ошибка: укажите название города"

    try:
        url = "https://api.weatherapi.com/v1/current.json"
        params = {"key": api_key, "q": city, "lang": "ru"}
        resp = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        if resp.status_code == 401:
            return "Ошибка: неверный API-ключ WeatherAPI. Проверьте WEATHERAPI_KEY в .env"
        resp.raise_for_status()
        data = resp.json()

        loc = data.get("location", {})
        curr = data.get("current", {})
        cond = curr.get("condition", {})

        found_name = loc.get("name", city)
        country = loc.get("country", "")
        temp = curr.get("temp_c")
        feels = curr.get("feelslike_c")
        desc = cond.get("text", "—")
        humidity = curr.get("humidity")
        pressure = curr.get("pressure_mb")
        wind_speed = curr.get("wind_kph")
        cloudiness = curr.get("cloud")

        parts = [
            f"Погода в {found_name}" + (f" ({country})" if country else "") + ":",
            f"Температура: {temp}°C (ощущается как {feels}°C)" if temp is not None else "",
            f"Описание: {desc}",
            f"Влажность: {humidity}%" if humidity is not None else "",
            f"Давление: {pressure} гПа" if pressure is not None else "",
            f"Ветер: {wind_speed} км/ч" if wind_speed is not None else "",
            f"Облачность: {cloudiness}%" if cloudiness is not None else "",
        ]
        return "\n".join(p for p in parts if p)

    except requests.exceptions.Timeout:
        return "Ошибка: таймаут при запросе к API погоды. Попробуйте позже."
    except requests.exceptions.RequestException as e:
        if hasattr(e, "response") and e.response is not None:
            try:
                err = e.response.json()
                msg = err.get("error", {}).get("message", str(e))
                return f"Ошибка WeatherAPI: {msg}"
            except Exception:
                pass
        return f"Ошибка при запросе погоды: {e}"
    except (KeyError, IndexError, TypeError) as e:
        return f"Ошибка при разборе ответа API: {e}"


@tool
def get_news(query: str) -> str:
    """Поиск последних новостей по заданной теме или региону.

    Используйте этот инструмент, когда пользователь спрашивает о новостях,
    событиях, происходящих в мире, стране или по теме (например: ИИ, экономика, спорт).
    Аргумент query — поисковый запрос (например: Казахстан, искусственный интеллект, Москва).
    """
    api_key = _get_news_api_key()
    if not api_key:
        return "Ошибка: API-ключ NewsAPI не настроен. Добавьте NEWSAPI_KEY в .env"

    query = (query or "").strip()
    if not query:
        return "Ошибка: укажите поисковый запрос для новостей"

    try:
        url = "https://newsapi.org/v2/everything"
        params = {
            "q": query,
            "apiKey": api_key,
            "pageSize": 5,
            "sortBy": "publishedAt",
            "language": "ru",
        }
        resp = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        if data.get("status") != "ok":
            msg = data.get("message", "Неизвестная ошибка NewsAPI")
            return f"Ошибка NewsAPI: {msg}"

        articles = data.get("articles", [])
        if not articles:
            return f"По запросу «{query}» новостей не найдено."

        lines = [f"Последние новости по запросу «{query}»:"]
        for i, art in enumerate(articles, 1):
            title = art.get("title") or "Без заголовка"
            desc = art.get("description") or ""
            source = art.get("source", {}).get("name", "")
            url_link = art.get("url", "")
            lines.append(f"\n{i}. {title}")
            if desc:
                lines.append(f"   {desc[:200]}{'...' if len(desc) > 200 else ''}")
            if source:
                lines.append(f"   Источник: {source}")
            if url_link:
                lines.append(f"   Ссылка: {url_link}")

        return "\n".join(lines)

    except requests.exceptions.Timeout:
        return "Ошибка: таймаут при запросе к NewsAPI. Попробуйте позже."
    except requests.exceptions.RequestException as e:
        if hasattr(e, "response") and e.response is not None:
            try:
                err_data = e.response.json()
                msg = err_data.get("message", str(e))
                return f"Ошибка NewsAPI: {msg}"
            except Exception:
                pass
        return f"Ошибка при запросе новостей: {e}"
    except (KeyError, TypeError) as e:
        return f"Ошибка при разборе ответа NewsAPI: {e}"


def get_all_tools() -> list:
    """Возвращает список инструментов для агента."""
    return [get_weather, get_news]
