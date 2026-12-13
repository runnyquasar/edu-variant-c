"""
Клиент команды C: вызывает D (POST /confirmations)
URL соседа берётся из NEIGHBOR_URL (по умолчанию http://localhost:8084)
"""
import os
import json
import sys
import httpx
import time

NEIGHBOR_URL = os.environ.get("NEIGHBOR_URL", "http://localhost:8084")
TIMEOUT = 3


def call_confirmations(application_id, application_status, trace_id):
    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {"applicationId": application_id, "applicationStatus": application_status}
    start = time.time()
    try:
        resp = httpx.post(f"{NEIGHBOR_URL}/confirmations", json=body, headers=headers, timeout=TIMEOUT)
        duration_ms = int((time.time() - start) * 1000)
        return {
            "step": "C→D",
            "status": resp.status_code,
            "body": resp.json() if resp.text else None,
            "traceId": trace_id,
            "durationMs": duration_ms,
        }
    except httpx.TimeoutException:
        return {"step": "C→D", "error": "TIMEOUT", "traceId": trace_id, "timeout": TIMEOUT}
    except Exception as e:
        return {"step": "C→D", "error": str(e), "traceId": trace_id}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result = call_confirmations(
        application_id=input_data["applicationId"],
        application_status=input_data["applicationStatus"],
        trace_id=input_data.get("traceId", "trace-001"),
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
