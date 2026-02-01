"""
Configuration file for IPO monitoring automation
"""

# API Configuration
API_BASE_URL = "https://financialmodelingprep.com/api/v3"
API_KEY = ""  # Set via environment variable FMP_API_KEY

# Email Configuration  
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
EMAIL_FROM = ""  # Set via environment variable EMAIL_FROM
EMAIL_TO = ""    # Set via environment variable EMAIL_TO
EMAIL_PASSWORD = ""  # Set via environment variable EMAIL_PASSWORD

# Business Logic
MIN_OFFER_AMOUNT = 200_000_000  # $200 million
DUBAI_TIMEZONE = "Asia/Dubai"