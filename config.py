import os

# 1. Watchlist configuration
# Key: Target Stock, Value: Reference Stocks for comparison
WATCHLIST = {
    "SHB": ["HDB", "ACB"],
    "VND": ["SSI", "VIX"]
}

# 1.1 Commodity Mapping for Targets
COMMODITY_MAPPING = {
    "HPG": "steel"
}

# 2. Benchmark Configuration (Option B: Custom VN-Index excluding VIC and VHM)
BENCHMARK_INDEX = "VNINDEX"
EXCLUDED_FROM_BENCHMARK = ["VIC", "VHM"]

# 3. Time interval for scheduler
INTERVAL_MINUTES = 10
REPORT_INTERVAL_CYCLES = 3  # Báo cáo toàn diện mỗi 3 chu kỳ (30 phút)

# 4. Data source to use
DATA_SOURCE = "KBS"

from dotenv import load_dotenv

# Tải cấu hình từ file .env (nếu có) để bảo mật API Key
load_dotenv()

# 5. APIs Keys and Tokens
# Please set these as environment variables before running the application, or replace them here directly (not recommended for security)
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_API_KEY_OVERALL = os.environ.get("GEMINI_API_KEY_OVERALL", "")

GEMINI_MODEL = "gemini-3.5-flash"

