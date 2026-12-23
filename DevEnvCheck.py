import os
from dotenv import load_dotenv

# .env 파일의 환경 변수를 로드
load_dotenv()

class DevEnvConfig:
    ENV_MODE = os.getenv("ENV_MODE", "development")
    API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
    SECRET_KEY = os.getenv("SECRET_KEY")

if __name__ == "__main__":
    print(f"현재 실행 환경: {DevEnvConfig.ENV_MODE}")
    print(f"API 주소: {DevEnvConfig.API_BASE_URL}")
