import time

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from project.app.api.endpoints import auth, currency
from project.app.core.logging_config import setup_logging, get_logger
from uuid import uuid4

app = FastAPI(
    docs_url='/docs',
)

setup_logging()
logger = get_logger()


@app.middleware("http")
async def log_middleware(request: Request, call_next):
    request_id = str(uuid4())
    start = time.perf_counter()

    req_log = logger.bind(request_id=request_id)
    try:
        response = await call_next(request)
        duration_ms = (time.perf_counter() - start) * 1000

        msg = f'{request.method} {request.url.path} -> {response.status_code} ({duration_ms:.1f} ms)'
        if response.status_code >= 500:
            req_log.error(msg)
        elif response.status_code >= 400:
            req_log.warning(msg)
        else:
            req_log.info(msg)

        response.headers["X-REQUEST-ID"] = request_id
        return response
    except Exception:
        duration_ms = (time.perf_counter() - start) * 1000
        req_log.exception(f"{request.method} {request.url.path} -> 500 ({duration_ms:.1f} ms)")
        return JSONResponse(status_code=500, content={"success": False, "request_id": request_id})

@app.get('/')
async def welcome():
    return {"message": "Welcome to FastAPI!"}

app.include_router(auth.router)
app.include_router(currency.router)