import grpc
import numpy as np
import sys
import os

# Добавляем путь для импорта сгенерированных файлов
sys.path.append('.')
from protos import model_pb2
from protos import model_pb2_grpc

def test_health():
    """Тестирование health endpoint"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = model_pb2_grpc.PredictionServiceStub(channel)
        response = stub.Health(model_pb2.HealthRequest())
        print("Health check:")
        print(f"  Status: {response.status}")
        print(f"  Model Version: {response.model_version}")
        return response

def test_predict():
    """Тестирование predict endpoint"""
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = model_pb2_grpc.PredictionServiceStub(channel)
        
        # Пример фичей (замените на реальные для вашей модели)
        # Для примера - 4 фичи как у Iris dataset
        features = [5.1, 3.5, 1.4, 0.2]
        
        request = model_pb2.PredictRequest(features=features)
        response = stub.Predict(request)
        
        print("\nPrediction:")
        print(f"  Prediction: {response.prediction}")
        print(f"  Confidence: {response.confidence:.4f}")
        print(f"  Model Version: {response.model_version}")
        return response

def main():
    try:
        test_health()
        test_predict()
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")

if __name__ == "__main__":
    main()