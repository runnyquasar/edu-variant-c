"""
Service C — Application Registration (готовая реализация)
POST /applications
"""
import time
import uuid
from fastapi import FastAPI, Header
from fastapi.responses import JSONResponse
from starlette.requests import Request

app = FastAPI(title="Applications Service", version="1.0.0")

# Хранилище заявок в памяти
APPLICATIONS = {}


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "applications"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/applications", status_code=201)
async def create_application(
    request: Request,
    x_trace_id: str = Header(None),
):
    start = time.time()

    if x_trace_id is None:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=422,
            content={"code": "MISSING_TRACE_ID", "durationMs": duration_ms},
        )

    try:
        body = await request.json()
        learner_id = body["learnerId"]
        course_id = body["courseId"]
        cohort_id = body["cohortId"]
        decision = body["decision"]
        eligibility_id = body["eligibilityId"]
    except Exception:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=422,
            content={"code": "INVALID_REQUEST", "message": "learnerId, courseId, cohortId, decision, eligibilityId required", "durationMs": duration_ms},
        )

    if decision != "ALLOWED" or not eligibility_id:
        duration_ms = int((time.time() - start) * 1000)
        return JSONResponse(
            status_code=422,
            content={"code": "ELIGIBILITY_NOT_CONFIRMED", "message": "ALLOWED decision and non-empty eligibilityId required", "durationMs": duration_ms},
        )

    application_id = f"app-{str(uuid.uuid4())[:6]}"
    APPLICATIONS[application_id] = {
        "learnerId": learner_id,
        "courseId": course_id,
        "cohortId": cohort_id,
        "eligibilityId": eligibility_id,
    }
    duration_ms = int((time.time() - start) * 1000)

    return {
        "applicationId": application_id,
        "applicationStatus": "REGISTERED",
        "traceId": x_trace_id,
        "durationMs": duration_ms,
    }
