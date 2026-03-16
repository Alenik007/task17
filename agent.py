"""
ИИ-агент с инструментами погоды и новостей.

Использует LangGraph create_react_agent и LangChain tools.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.prebuilt import create_react_agent

from tools import get_all_tools

load_dotenv()

SYSTEM_PROMPT = """Ты — полезный ассистент с доступом к актуальной информации о погоде и новостях.

У тебя есть два инструмента:
1. get_weather — получить текущую погоду в городе (укажи название города)
2. get_news — поиск последних новостей по теме или региону (укажи поисковый запрос)

Используй инструменты по мере необходимости:
- Если пользователь спрашивает о погоде — вызови get_weather с названием города
- Если спрашивает о новостях — вызови get_news с поисковым запросом
- Если нужна и погода, и новости — вызови оба инструмента
- Отвечай на русском языке, структурированно и информативно
- Синтезируй данные из разных источников в связный ответ"""


def _get_llm() -> ChatOpenAI:
    """Создаёт LLM с поддержкой function calling."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY не найден. Добавьте ключ в .env"
        )
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        api_key=api_key,
    )


def create_agent(verbose: bool = False):
    """Создаёт агента с инструментами погоды и новостей."""
    llm = _get_llm()
    tools = get_all_tools()
    agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)
    return agent


def run_agent(query: str, verbose: bool = False) -> str:
    """
    Выполняет запрос к агенту и возвращает текстовый ответ.

    Args:
        query: Вопрос пользователя
        verbose: Выводить ли отладочную информацию

    Returns:
        Текстовый ответ агента
    """
    agent = create_agent(verbose=verbose)
    config = {"configurable": {}}
    if verbose:
        config["configurable"]["recursion_limit"] = 15

    result = agent.invoke(
        {"messages": [HumanMessage(content=query)]},
        config=config,
    )

    messages = result.get("messages", [])
    if not messages:
        return "Агент не вернул ответ."

    for msg in reversed(messages):
        if isinstance(msg, AIMessage) and msg.content:
            return str(msg.content)

    return "Агент завершил работу без текстового ответа."
