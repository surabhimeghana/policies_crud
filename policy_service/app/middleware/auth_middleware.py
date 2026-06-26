from fastapi import Request
from fastapi.responses import JSONResponse


async def authenticate_user(request: Request, call_next):

    public_paths = [
        "/health",
        "/docs",
        "/openapi.json",
        "/redoc"
    ]

    if request.url.path in public_paths:
        return await call_next(request)

    token = request.headers.get("Authorization")

    if token != "Bearer admin-token":
        return JSONResponse(
            status_code=401,
            content={"detail": "Unauthorized"}
        )

    return await call_next(request)