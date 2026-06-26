from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.routes.policy_routes import router as policy_router
from app.routes.auth_routes import router as auth_router

app = FastAPI(
    title="Policy Lookup Service",
    description="CRUD API for Insurance Policies",
    version="1.0"
)


@app.middleware("http")
async def authenticate_user(request: Request, call_next):

    public_paths = [
        "/login",
        "/health",
        "/docs",
        "/openapi.json",
        "/redoc"
    ]

    if request.url.path in public_paths:
        return await call_next(request)

    role = request.cookies.get("role")

    if not role:
        return JSONResponse(
            status_code=401,
            content={"detail": "Please login first"}
        )

    return await call_next(request)


@app.get("/health")
def health():
    return {"status": "API is running"}


app.include_router(auth_router)
app.include_router(policy_router)