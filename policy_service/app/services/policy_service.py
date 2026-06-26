from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.policy_model import Policy as PolicyModel


def get_all_policies(db: Session):
    return db.query(PolicyModel).all()


def get_policy_by_id(policy_id: int, db: Session):

    policy = db.query(PolicyModel).filter(
        PolicyModel.policy_id == policy_id
    ).first()

    if not policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    return policy


def create_new_policy(policy, db: Session):

    existing_policy = db.query(PolicyModel).filter(
        PolicyModel.policy_id == policy.policy_id
    ).first()

    if existing_policy:
        raise HTTPException(
            status_code=409,
            detail="Policy ID already exists"
        )

    new_policy = PolicyModel(
        policy_id=policy.policy_id,
        policy_holder=policy.policy_holder,
        policy_type=policy.policy_type,
        premium_amount=policy.premium_amount
    )

    db.add(new_policy)
    db.commit()
    db.refresh(new_policy)

    return {
        "message": "Policy created successfully",
        "policy": new_policy
    }


def update_existing_policy(policy_id: int, policy, db: Session):

    existing_policy = db.query(PolicyModel).filter(
        PolicyModel.policy_id == policy_id
    ).first()

    if not existing_policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    if policy.policy_id != policy_id:
        raise HTTPException(
            status_code=400,
            detail="Policy ID in URL and body must match"
        )

    existing_policy.policy_holder = policy.policy_holder
    existing_policy.policy_type = policy.policy_type
    existing_policy.premium_amount = policy.premium_amount

    db.commit()
    db.refresh(existing_policy)

    return {
        "message": "Policy updated successfully",
        "policy": existing_policy
    }


def patch_existing_policy(policy_id: int, policy_update, db: Session):

    existing_policy = db.query(PolicyModel).filter(
        PolicyModel.policy_id == policy_id
    ).first()

    if not existing_policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    update_data = policy_update.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_policy, key, value)

    db.commit()
    db.refresh(existing_policy)

    return {
        "message": "Policy partially updated successfully",
        "policy": existing_policy
    }


def delete_existing_policy(policy_id: int, db: Session):

    existing_policy = db.query(PolicyModel).filter(
        PolicyModel.policy_id == policy_id
    ).first()

    if not existing_policy:
        raise HTTPException(
            status_code=404,
            detail="Policy not found"
        )

    db.delete(existing_policy)
    db.commit()

    return {
        "message": "Policy deleted successfully"
    }