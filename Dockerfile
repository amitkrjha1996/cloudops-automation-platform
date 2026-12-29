FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    CLOUDOPS_DASHBOARD_DIR=/app/applications/dashboard \
    PORT=7860
WORKDIR /app

RUN addgroup --system app && adduser --system --ingroup app app
COPY pyproject.toml README.md ./
COPY applications/api/cloudops ./applications/api/cloudops
COPY applications/dashboard ./applications/dashboard
RUN pip install --no-cache-dir .

USER app
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD-SHELL python -c "import os,urllib.request; urllib.request.urlopen('http://127.0.0.1:'+os.getenv('PORT','7860')+'/health', timeout=2)"
CMD ["sh", "-c", "uvicorn cloudops.main:app --host 0.0.0.0 --port ${PORT:-7860}"]
