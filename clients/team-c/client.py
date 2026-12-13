"""
Клиент команды C: вызывает D (POST /confirmations).
TODO: реализуйте HTTP-клиент для вызова сервиса D.
URL сервиса D передаётся через NEIGHBOR_URL.
"""
import os
import json
import sys
import httpx

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "")
TIMEOUT = 3


def call_confirmations(application_id, application_status, trace_id):
    # TODO: реализуйте вызов POST {NEIGHBOR_URL}/confirmations
    print("TODO: implement call to confirmations service", file=sys.stderr)
    return {"error": "not implemented"}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_confirmations(
        application_id=input_data.get("applicationId"),
        application_status=input_data.get("applicationStatus"),
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
