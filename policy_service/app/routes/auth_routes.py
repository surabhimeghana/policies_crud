import os

from dotenv import load_dotenv
from fastapi import APIRouter
from fastapi import Response
from fastapi import HTTPException

from app.schemas.auth_schema import LoginRequest

load_dotenv()

router = APIRouter(
    tags=["Authentication"]
)

@router.post("/login")
def login(
    login_data: LoginRequest,
    response: Response
):

    if (
        login_data.username == os.getenv("ADMIN_USERNAME")
        and
        login_data.password == os.getenv("ADMIN_PASSWORD")
    ):

        response.set_cookie(
            key="role",
            value="admin"
        )

        return {
            "message": "Admin login successful"
        }

    if (
        login_data.username == os.getenv("USER_USERNAME")
        and
        login_data.password == os.getenv("USER_PASSWORD")
    ):

        response.set_cookie(
            key="role",
            value="user"
        )

        return {
            "message": "User login successful"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )