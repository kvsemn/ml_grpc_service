# gRPC ML Service

gRPC сервис для ML-предсказаний с Docker контейнеризацией.

## Структура проекта

ml_grpc_service/
├── protos/
│ └── model.proto
├── server/
│ └── server.py
├── client/
│ └── client.py
├── models/
│ └── model.pkl
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── train_model.py
└── README.md

## Запуск

### 1. Локальная разработка

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Сгенерируйте gRPC файлы:
```bash
python -m grpc_tools.protoc -I./protos --python_out=. --grpc_python_out=. ./protos/model.proto
```

3. Обучите тестовую модель:
```bash
python3 train_model.py
```

4. Запустите сервер:
```bash
python3 -m server.server
```

5. Протестируйте клиентом:
```bash
python3 -m client.client
```

### 2. Docker 

1. Соберите образ:
```bash
docker build -t grpc-ml-service .
```

2. Запустите контейнер:
```bash
docker run -p 50051:50051 grpc-ml-service
```

3. Тестирование эндпоинтов
```bash
grpcurl -plaintext localhost:50051 mlservice.v1.PredictionService.Health
```