import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    # Segurança / CORS
    ALLOWED_ORIGINS = [
        origin.strip()
        for origin in os.getenv("ALLOWED_ORIGINS", "").split(",")
        if origin.strip()
    ]

    # SMTP
    SMTP_HOST = os.getenv("SMTP_HOST")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 465))
    SMTP_USERNAME = os.getenv("SMTP_USERNAME")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
    SMTP_USE_SSL = os.getenv("SMTP_USE_SSL", "True").lower() == "true"

    MAIL_TO = os.getenv("MAIL_TO")
    MAIL_FROM = os.getenv("MAIL_FROM")

    # Rate limit
    RATE_LIMIT = os.getenv("RATE_LIMIT", "5 per minute")