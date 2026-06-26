from fastapi import Cookie, HTTPException


def admin_required(role: str = Cookie(None)):

    if role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admin can perform this action"
        )

    return role