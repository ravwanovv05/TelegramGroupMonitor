import os
from pathlib import Path
from zoneinfo import ZoneInfo
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / '.env')

TOKEN = os.getenv('TOKEN', '')
ownerID = os.getenv('OWNER_ID', '0')
groupID = os.getenv('GROUP_ID', '0')

reportHour = int(os.getenv('REPORT_HOUR', '9'))
reportMinute = int(os.getenv('REPORT_MINUTE', '0'))

timeZone = ZoneInfo('Asia/Tashkent')
dbPath = BASE_DIR / 'messages.db'

def validate_config():
    if not TOKEN:
        raise ValueError('Bot Token is missing in .env')

    if ownerID == 0:
        raise ValueError('Set Owner ID in .env')

    if not 0 <= reportHour <= 23:
        raise ValueError('Report Hour must be between 0 and 23')

    if not 0 <= reportMinute <= 59:
        raise ValueError('Report Minute must be between 0 and 59')