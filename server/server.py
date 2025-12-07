import grpc
from concurrent import futures
import numpy as np
import pickle
import os
import sys
from datetime import datetime

# Добавляем путь для импорта сгенерированных файлов
sys.path.append('.')
from protos import model_pb2
from protos import model_pb2_grpc

class PredictionServicer(model_pb2_grpc.PredictionServiceServicer):
    def __init__(self, model_path, model_version):
        self.model_version = model_version
        self.model = self.load_model(model_path)
        print(f"Model loaded: {self.model_version}")
    
    def load_model(self, model_path):
        """Загрузка ML-модели"""
        try:
            with open(model_path, 'rb') as f:
                return pickle.load(f)
        except Exception as e:
            print(f"Error loading model: {e}")
            # Возвращаем заглушку для тестирования
            class DummyModel:
                def predict(self, X):
                    return np.random.choice([0, 1], size=len(X))
                def predict_proba(self, X):
                    prob = np.random.uniform(0.5, 1.0, size=(len(X), 2))
                    return prob
            return DummyModel()
    
    def Health(self, request, context):
        """Метод для проверки здоровья сервиса"""
        return model_pb2.HealthResponse(
            status="ok",
            model_version=self.model_version
        )
    
    def Predict(self, request, context):
        """Метод для предсказаний"""
        try:
            # Преобразуем features в numpy array
            features = np.array(request.features).reshape(1, -1)
            
            # Получаем предсказание
            prediction = self.model.predict(features)[0]
            
            # Получаем вероятность
            if hasattr(self.model, 'predict_proba'):
                confidence = self.model.predict_proba(features)[0][int(prediction)]
            else:
                confidence = 0.9  # Значение по умолчанию
            
            return model_pb2.PredictResponse(
                prediction=str(prediction),
                confidence=float(confidence),
                model_version=self.model_version
            )
        except Exception as e:
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Prediction error: {str(e)}")
            return model_pb2.PredictResponse()

def serve():
    # Чтение переменных окружения
    port = os.getenv("PORT", "50051")
    model_path = os.getenv("MODEL_PATH", "/app/models/model.pkl")
    model_version = os.getenv("MODEL_VERSION", "v1.0.0")
    
    # Создание сервера
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    servicer = PredictionServicer(model_path, model_version)
    model_pb2_grpc.add_PredictionServiceServicer_to_server(servicer, server)
    
    # Запуск сервера
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"Server started on port {port}")
    print(f"Model version: {model_version}")
    print(f"Model path: {model_path}")
    
    # Ожидание завершения
    server.wait_for_termination()

if __name__ == "__main__":
    serve()