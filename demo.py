#!/usr/bin/env python
"""
Демонстрация работы ИИ-агента: минимум 5 запросов.

Запуск: python demo.py
"""

from agent import run_agent

DEMO_QUERIES = [
    "Какая сейчас погода в Москве?",
    "Какие последние новости про искусственный интеллект?",
    "Какая погода в Алматы и есть ли какие-нибудь важные новости о Казахстане?",
    "Стоит ли мне ехать в Стамбул на этой неделе? Какая там погода и что там происходит?",
    "Какая погода в Лондоне и какие новости о Великобритании?",
]


def main():
    print("=" * 70)
    print("  Демонстрация ИИ-агента: погода и новости")
    print("=" * 70)

    for i, query in enumerate(DEMO_QUERIES, 1):
        print(f"\n--- Запрос {i}/{len(DEMO_QUERIES)} ---")
        print(f"Вопрос: {query}")
        print("-" * 50)
        try:
            answer = run_agent(query)
            print(f"Ответ:\n{answer}")
        except Exception as e:
            print(f"Ошибка: {e}")
        print()

    print("=" * 70)
    print("  Демонстрация завершена")
    print("=" * 70)


if __name__ == "__main__":
    main()
