#!/usr/bin/env python
"""
Веб-приложение для ИИ-агента с погодой и новостями.
Запуск: streamlit run app.py
"""

import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agent import run_agent


st.set_page_config(
    page_title="ИИ-агент: Погода и новости",
    page_icon="🌤️",
    layout="centered",
)

# Предупреждение о ключах
if not os.getenv("WEATHERAPI_KEY") or not os.getenv("NEWSAPI_KEY"):
    st.warning(
        "Добавьте WEATHERAPI_KEY и NEWSAPI_KEY в .env. "
        "Бесплатно: [WeatherAPI](https://www.weatherapi.com/signup.aspx) · [NewsAPI](https://newsapi.org)"
    )

st.title("🌤️ ИИ-агент: Погода и новости")
st.markdown(
    "Задайте вопрос — агент получит актуальные данные о погоде и/или новостях "
    "и сформирует ответ. Например: «Какая погода в Москве?», «Новости про ИИ», "
    "«Погода в Алматы и новости о Казахстане»."
)

query = st.text_input(
    "Ваш вопрос",
    placeholder="Например: Какая погода в Москве и есть ли важные новости о России?",
    help="Введите вопрос о погоде, новостях или комбинированный запрос",
)

if st.button("Отправить", type="primary"):
    if not query or not query.strip():
        st.error("Введите вопрос.")
    else:
        with st.spinner("Агент обрабатывает запрос..."):
            try:
                answer = run_agent(query.strip())
                st.success("Готово!")
                st.subheader("Ответ")
                st.markdown(answer)
            except ValueError as e:
                st.error(str(e))
                st.info(
                    "Проверьте настройку API-ключей. См. README.md и .env.example"
                )
            except Exception as e:
                st.error(f"Ошибка: {e}")
                st.info(
                    "Проверьте, что в .env указаны OPENAI_API_KEY, "
                    "WEATHERAPI_KEY и NEWSAPI_KEY. См. README.md и .env.example"
                )
