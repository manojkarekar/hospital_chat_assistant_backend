from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse,FileResponse
from fastapi.middleware.cors import CORSMiddleware
from apps.api_routers import api_routers
from starlette.middleware.gzip import GZipMiddleware

app = FastAPI()

origins = [
    "http://localhost:3000",  # react.js dev server
    "http://localhost:5173",  # react.js dev server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(GZipMiddleware, minimum_size=500)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "status_code" : exc.status_code}
    )

app.include_router(api_routers)