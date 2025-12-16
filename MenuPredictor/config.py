# config.py
from pathlib import Path

# Корень проекта = папка, где лежит этот config.py
BASE_DIR = Path(__file__).resolve().parent

# Данные
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

BUSINESS_PATH = RAW_DIR / "yelp_academic_dataset_business.json"
REVIEW_PATH   = RAW_DIR / "yelp_academic_dataset_review.json"

# Фильтр ресторанов
RESTAURANT_KEYWORD = "Restaurants"
