# Usado pelo Hugging Face Spaces (SDK Docker), Koyeb e também pelo Render (modo Docker).
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    FLET_SESSION_TIMEOUT=900 \
    PORT=7860

# Roda como usuário comum (não como root)
RUN useradd --create-home --uid 1000 app
WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY --chown=app:app . .
USER app

EXPOSE 7860
# SUPABASE_URL e SUPABASE_KEY entram pelo painel da hospedagem (nunca no Dockerfile)
CMD ["python", "main.py"]
