import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = os.getenv('TOOLSHOP_BASE_URL', 'https://practicesoftwaretesting.com').rstrip('/')
EMAIL = os.getenv('TOOLSHOP_EMAIL', 'customer@practicesoftwaretesting.com')
PASSWORD = os.getenv('TOOLSHOP_PASSWORD', 'welcome01')
