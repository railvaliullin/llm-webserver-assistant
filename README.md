# Ассистент по управлению web-сервером (Ollama)

Скрипт на Python 3 — консольный ассистент на базе локальной LLM из Ollama. Он отвечает на вопросы по управлению web-сервером строго по инструкции из файла `instructions.md`. RAG не используется: документация короткая, поэтому целиком передаётся модели в системном промпте. На вопросы вне инструкции ассистент отвечает, что информации нет.

## Требования

- Python 3.9+
- [Ollama](https://ollama.com/download), запущенная на `localhost:11434`
- Модель Ollama: `qwen2.5:3b`

## Установка

```powershell
git clone https://github.com/railvaliullin/llm-webserver-assistant.git
cd llm-webserver-assistant
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen2.5:3b
```

## Запуск

```powershell
python assistant.py
```

Другая модель или файл инструкции:

```powershell
python assistant.py --model <имя_модели> --docs instructions.md
```

Для выхода введите `exit`.

## Файлы

- `assistant.py` — скрипт ассистента
- `instructions.md` — документация по управлению web-сервером
- `requirements.txt` — зависимости
- `example_dialog.md` — пример диалога

## Пример диалога

См. [example_dialog.md](example_dialog.md).