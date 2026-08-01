from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.schemas.user import UserCreate, UserUpdate, UserResponse

user_router = APIRouter()

@user_router.get("/users", response_model=dict)
def get_users(limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    users = db.query(User).offset(offset).limit(limit).all()
    total = db.query(User).count()
    users = [UserResponse.model_validate(x, from_attributes=True) for x in users]
    return {"items": users, "total": total}

@user_router.get("/users/{id}", response_model=UserResponse)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    return user

@user_router.post("/users", response_model=UserResponse, status_code=201)
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    user = User(**{k: v for k, v in user_in.dict().items() if k in User.__table__.columns.keys()})
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@user_router.put("/users/{id}", response_model=UserResponse)
def update_user(id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in user_in.dict(exclude_unset=True).items():
        setattr(user, key, value)
    db.commit()
    db.refresh(user)
    return user

@user_router.delete("/users/{id}", status_code=204)
def delete_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(user)
    db.commit()