FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m -u 10001 folio && mkdir datos && chown folio datos
COPY servicio/ servicio/
COPY interfaz/ interfaz/
USER folio

EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s --retries=5 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/salud')"
CMD ["sh", "-c", "python -m servicio.preparar && exec python -m uvicorn servicio.main:app --host 0.0.0.0 --port 8000"]
