from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Policy(Base):
    __tablename__ = "policies"

    policy_id = Column(Integer, primary_key=True)
    policy_holder = Column(String)
    policy_type = Column(String)
    premium_amount = Column(Integer)