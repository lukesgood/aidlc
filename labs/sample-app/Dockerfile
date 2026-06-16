# Lab 03 (Operations) — 컨테이너 배포 산출물
FROM python:3.11-slim

WORKDIR /app

# psycopg(PostgreSQL) 빌드를 위한 최소 의존성
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# 운영에서 PostgreSQL을 쓰려면 psycopg를 추가 설치
RUN pip install --no-cache-dir -r requirements.txt "psycopg[binary]>=3.1"

COPY app ./app

EXPOSE 8000

# 헬스체크 (Observability)
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
