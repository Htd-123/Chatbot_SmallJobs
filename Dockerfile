FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir \
    flask \
    google-genai \
    pypdf \
    gunicorn

COPY . .

ENV PORT=8080

CMD ["python", "main.py"]