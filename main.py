import logging
from concurrent import futures
import grpc
from proto import ai_pb2, ai_pb2_grpc 


class AIService(ai_pb2_grpc.AIServiceServicer):
    def Ping(self, request: ai_pb2.PingRequest, context: grpc.ServicerContext) -> ai_pb2.PingResponse:
        return ai_pb2.PingResponse()


def serve(host: str, port: int, max_workers: int) -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=max_workers))
    ai_pb2_grpc.add_AIServiceServicer_to_server(AIService(), server)

    bind_addr = f"{host}:{port}"
    server.add_insecure_port(bind_addr)
    server.start()

    logging.info("gRPC server is listening on %s", bind_addr)
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logging.info("Shutdown signal received, stopping server...")
        server.stop(grace=5)



if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    serve(host="0.0.0.0", port=50051, max_workers=10)
