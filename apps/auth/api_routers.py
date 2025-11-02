from fastapi import APIRouter
from fastapi.responses import JSONResponse


auth_api = APIRouter()

@auth_api.post("/login")
async def login():
    return JSONResponse(content={ "message":"login api call..."  }, status_code=200)