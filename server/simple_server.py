import grpc
from concurrent import futures
import sys
import os
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from protos import model_pb2
from protos import model_pb2_grpc

class SimpleServicer(model_pb2_grpc.PredictionServiceServicer):
    def Health(self, request, context):
        print("Health check called")
        return model_pb2.HealthResponse(
            status="ok",
            model_version="v1.0.0"
        )
    
    def Predict(self, request, context):
        print(f"Predict called with {len(request.features)} features")
        return model_pb2.PredictResponse(
            prediction="1",
            confidence=0.95,
            model_version="v1.0.0"
        )

def serve():
    port = "50051"
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    model_pb2_grpc.add_PredictionServiceServicer_to_server(SimpleServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"✅ Server started on port {port}")
    print("Waiting for connections...")
    
    # Keep server running
    try:
        while True:
            time.sleep(86400)  # 24 hours
    except KeyboardInterrupt:
        server.stop(0)
        print("Server stopped")

if __name__ == "__main__":
    serve()