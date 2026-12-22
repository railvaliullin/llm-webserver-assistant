import argparse
import re
import sys
from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "qwen2.5:3b"

SYSTEM_TEMPLATE = """Ты — ассистент по управлению web-сервером.
Отвечай ТОЛЬКО на основе документации ниже. Не придумывай команды и флаги,
которых в документации нет. Отвечай кратко, на языке пользователя,
команды выводи в блоке кода.

Если вопрос не относится к управлению web-сервером или ответа нет
в документации, ответь: "В инструкции нет информации по этому вопросу."

Если в команде нужен параметр, которого пользователь не назвал
(например, pid или log level), подставь плейсхолдер из документации
и объясни, что это за параметр. Не выдумывай значения.

=== ДОКУМЕНТАЦИЯ ===
{docs}
=== КОНЕЦ ДОКУМЕНТАЦИИ ==="""


def ask(model, messages):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "think": False,
        "options": {"temperature": 0},
    }
    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=300)
        r.raise_for_status()
    except requests.exceptions.ConnectionError:
        sys.exit("Не удалось подключиться к Ollama. Запущена ли она?")
    except requests.exceptions.HTTPError as e:
        sys.exit(f"Ошибка Ollama: {e}\n{r.text}")
    text = r.json()["message"]["content"]
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


def main():
    parser = argparse.ArgumentParser(description="Ассистент по управлению web-сервером")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="имя модели Ollama")
    parser.add_argument("--docs", default="instructions.md", help="файл с инструкцией")
    args = parser.parse_args()

    docs_path = Path(__file__).parent / args.docs
    if not docs_path.exists():
        sys.exit(f"Файл с инструкцией не найден: {docs_path}")
    docs = docs_path.read_text(encoding="utf-8")

    messages = [{"role": "system", "content": SYSTEM_TEMPLATE.format(docs=docs)}]
    print(f"Модель: {args.model}. Задавайте вопросы (выход: exit).\n")

    while True:
        try:
            question = input("Вы: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() in {"exit", "quit", "выход"}:
            break
        if not question:
            continue
        messages.append({"role": "user", "content": question})
        answer = ask(args.model, messages)
        messages.append({"role": "assistant", "content": answer})
        print(f"\nАссистент: {answer}\n")


if __name__ == "__main__":
    main()