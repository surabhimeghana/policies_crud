from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth import admin_required

from app.database.db import get_db


from app.schemas.policy_schema import Policy, PolicyUpdate
from app.services.policy_service import (
    get_all_policies,
    get_policy_by_id,
    create_new_policy,
    update_existing_policy,
    patch_existing_policy,
    delete_existing_policy
)

router = APIRouter(
    prefix="/policies",
    tags=["Policies"]
)


@router.get("")
def get_policies(db: Session = Depends(get_db)):
    return get_all_policies(db)


@router.get("/{policy_id}")
def get_policy(
    policy_id: int,
    db: Session = Depends(get_db),
):
   
    return get_policy_by_id(policy_id, db)


@router.post("", status_code=201)
def create_policy(
    policy: Policy,
    db: Session = Depends(get_db),
    role: str = Depends(admin_required)
):
    return create_new_policy(policy, db)


@router.put("/{policy_id}")
def update_policy(
    policy_id: int,
    policy: Policy,
    db: Session = Depends(get_db)
):
    return update_existing_policy(policy_id, policy, db)


@router.patch("/{policy_id}")
def patch_policy(
    policy_id: int,
    policy: PolicyUpdate,
    db: Session = Depends(get_db)
):
    return patch_existing_policy(policy_id, policy, db)


@router.delete("/{policy_id}")
def delete_policy(
    policy_id: int,
    db: Session = Depends(get_db),
    role: str = Depends(admin_required)
):
    return delete_existing_policy(policy_id, db)

