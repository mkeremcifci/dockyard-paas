from python:3.12-slim

WORKDIR /app

RUN USERADD --create-home --shell /bin/bash appuser

RUN pip install --no-cache-dir --upgrade pip

COPY --chown=appuser:appsuer app.py .

USER appuser 

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]