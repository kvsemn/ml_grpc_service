FROM python:3.11-slim

# Установка переменных окружения
ENV PORT=50051 \
    MODEL_PATH=/app/models/model.pkl \
    MODEL_VERSION=v1.0.0 \
    PYTHONPATH=/app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Создание рабочей директории
WORKDIR /app

# Копирование зависимостей
COPY requirements.txt .

# Установка Python зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Генерация gRPC файлов
RUN python -m grpc_tools.protoc -I./protos --python_out=. --grpc_python_out=. ./protos/model.proto

# Создание директории для модели
RUN mkdir -p /app/models

# Открытие порта
EXPOSE 50051

# Запуск сервера
CMD ["python", "-m", "server.server"]