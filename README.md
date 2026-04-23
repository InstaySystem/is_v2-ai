# AI gRPC Service + Hotel Booking ML Assets

This repository contains two main parts:

- A Python `gRPC server` that exposes APIs via Protocol Buffers.
- `ML assets` for a hotel booking cancellation prediction task (pre-trained).

At the moment, the gRPC API only implements a `Ping` endpoint for connectivity health checks.

## Project Structure

```text
.
├── main.py
├── pyproject.toml
├── poetry.lock
├── proto/
│   ├── ai.proto
│   ├── ai_pb2.py
│   ├── ai_pb2_grpc.py
│   └── __init__.py
├── ml/
│   ├── booking.ipynb
│   ├── booking_cancel_catboost.cbm
│   ├── booking_cancel_calibrator.pkl
│   ├── booking_cancel_meta.json
│   └── hotel_bookings.csv
└── README.md
```

## Environment Requirements

- Python `>=3.12`
- Poetry

Main dependencies declared in `pyproject.toml`:

- `grpcio`, `protobuf`
- `catboost`, `scikit-learn`, `pandas`, `numpy`, `joblib`
- `jupyter`, `ipykernel`

## Installation

```bash
poetry install
```

## Run the gRPC Server

```bash
poetry run python main.py
```

By default, the server listens on `0.0.0.0:50051`.

## Current API

Service: `ai.AIService`

RPC:

- `Ping(PingRequest) returns (PingResponse)`

The proto definition is in `proto/ai.proto`.

## Quick Ping Test (Python Client)

```python
import grpc
from proto import ai_pb2, ai_pb2_grpc

channel = grpc.insecure_channel("localhost:50051")
stub = ai_pb2_grpc.AIServiceStub(channel)
res = stub.Ping(ai_pb2.PingRequest())
print(res)  # PingResponse()
```

## Regenerate Protobuf/gRPC Files (when `ai.proto` changes)

Install tooling if needed:

```bash
poetry add --group dev grpcio-tools
```

Generate files:

```bash
poetry run python -m grpc_tools.protoc \
  -I./proto \
  --python_out=. \
  --grpc_python_out=. \
  ./proto/ai.proto
```

## ML Assets in `ml/`

The `ml/` folder includes the training notebook and artifacts for the `is_canceled` task:

- `booking_cancel_catboost.cbm`: CatBoost model
- `booking_cancel_calibrator.pkl`: probability calibrator
- `booking_cancel_meta.json`: feature metadata + metrics + threshold
- `hotel_bookings.csv`: training dataset

Some metrics stored in `booking_cancel_meta.json`:

- `calibrated_roc_auc`: `0.9568946245525719`
- `calibrated_pr_auc`: `0.9362031531430063`
- `calibrated_brier`: `0.08144665205479683`

## Notes

- `main.py` does not yet expose ML inference from `ml/` artifacts.
- If needed, you can extend `ai.proto` with prediction request/response messages and add a prediction RPC endpoint.
