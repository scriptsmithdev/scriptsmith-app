# Stage 1: Build
FROM python:3.12-slim AS build

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

COPY app.py .
COPY templates ./templates


# Stage 2: Runtime
FROM python:3.12-alpine

WORKDIR /app

COPY --from=build /install /usr/local
COPY --from=build /app /app

RUN adduser -D appuser && chown -R appuser:appuser /app

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
