import grpc
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from protos import model_pb2
from protos import model_pb2_grpc

def main():
    print("Testing connection to server...")
    
    try:
        # Пробуем подключиться с таймаутом
        with grpc.insecure_channel('localhost:50051', options=[
            ('grpc.connect_timeout_ms', 5000),
            ('grpc.enable_retries', 1)
        ]) as channel:
            stub = model_pb2_grpc.PredictionServiceStub(channel)
            
            print("1. Testing Health endpoint...")
            response = stub.Health(model_pb2.HealthRequest(), timeout=5)
            print(f"✅ Health: {response.status}, Version: {response.model_version}")
            
            print("\n2. Testing Predict endpoint...")
            predict_response = stub.Predict(
                model_pb2.PredictRequest(features=[1.0, 2.0, 3.0, 4.0]),
                timeout=5
            )
            print(f"✅ Prediction: {predict_response.prediction}")
            print(f"✅ Confidence: {predict_response.confidence}")
            print(f"✅ Model Version: {predict_response.model_version}")
            
    except grpc.RpcError as e:
        print(f"❌ gRPC Error: {e.code()} - {e.details()}")
        print("\nВозможные причины:")
        print("1. Сервер не запущен")
        print("2. Сервер работает на другом порту")
        print("3. Firewall блокирует соединение")
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    main()