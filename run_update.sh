#!/bin/bash

# Переходим в корень проекта
cd "$(dirname "$0")"

# Активируем виртуальное окружение (при наличии)
source venv/bin/activate

# Импортируем python-модуль и выполняем процедуру обновления
python -m src.database.fetch_api_data update_train_data