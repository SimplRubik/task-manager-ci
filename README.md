# Task Manager Project

Простой менеджер задач на Python с логированием и unit-тестами.

---

## Функционал

- Добавление задач
- Удаление задач
- Выполнение задач
- Просмотр списка задач
- Логирование всех действий в консоль (INFO+) и файл (DEBUG+)

---

## Установка

1. Клонируем проект:

```bash
git clone <URL_репозитория>
cd task_manager_project
Создаём и активируем виртуальное окружение:

bash
Копировать код
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
Устанавливаем зависимости:

bash
Копировать код
pip install -r requirements.txt
Запуск тестов
bash
Копировать код
python -m pytest -v
Логирование
Логи пишутся в консоль (INFO и выше) и в файл task_manager.log (DEBUG и выше).

Это помогает отслеживать работу программы и ошибки.

CI / GitHub Actions
Каждый пуш или pull request в ветку main автоматически запускает тесты через GitHub Actions.

Это гарантирует, что проект всегда рабочий.

yaml
Копировать код

Task Manager Project

A simple task manager in Python with logging and unit tests.

Features

Add tasks

Delete tasks

Complete tasks

View the task list

Log all actions to the console (INFO+) and to a file (DEBUG+)

Installation

Clone the project:

git clone <repository_URL>
cd task_manager_project


Create and activate a virtual environment:

# Create venv
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate


Install dependencies:

pip install -r requirements.txt

Running Tests
python -m pytest -v

Logging

Logs are written to the console (INFO and above) and to the file task_manager.log (DEBUG and above).

This helps track the program's execution and errors.

CI / GitHub Actions

Every push or pull request to the main branch automatically triggers tests via GitHub Actions.

This ensures the project is always functional.