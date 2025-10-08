#!/bin/bash
set -e  # при ошибке сразу остановиться

# Активируем виртуальное окружение, если используешь его
# source venv/bin/activate

# Устанавливаем зависимости
pip install -r requirements.txt

# Запускаем бота
python main.py
