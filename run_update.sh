cd "$(dirname "$0")"
source venv/bin/activate
python -m src.database.fetch_api_data update_train_data