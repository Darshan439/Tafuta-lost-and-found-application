# config.py
import uuid
import os
import dotenv
import datetime

from pathlib import Path
dotenv.load_dotenv(Path(__file__).parent / '.env')

# Configuration variables for the blueprint
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
USERS_ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
JWT_ACCESS_TOKEN_EXPIRES = datetime.timedelta(days=1)
JWT_REFRESH_TOKEN_EXPIRES = datetime.timedelta(days=1)
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{os.getenv('DATABASE_USER')}:{os.getenv('DATABASE_PASS')}@{os.getenv('DATABASE_HOST')}:{os.getenv('DATABASE_PORT', '3306')}/{os.getenv('DATABASE_NAME')}"