from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.items import Item
from app.schemas.item import ItemCreate, ItemUpdate, ItemResponse

item_router = APIRouter()

@item_router.get("/items")
def get_items(limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    items = db.query(Item).offset(offset).limit(limit).all()
    total = db.query(Item).count()
    return {"items": items, "total": total}


@item_router.get("/items/search")
def search_items(search: str = Query(None), grocery_list_id: int = Query(None), db: Session = Depends(get_db)):
    query = db.query(Item)
    if search:
        query = query.filter(Item.name.ilike(f"%{search}%"))
    if grocery_list_id:
        query = query.filter(Item.grocery_list_id == grocery_list_id)
    items = query.all()
    return {"items": items, "total": len(items)}


@item_router.get("/items/{id}")
def get_item(id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item


@item_router.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item_in: ItemCreate, db: Session = Depends(get_db)):
    item = Item(**{k: v for k, v in item_in.dict().items() if k in Item.__table__.columns.keys()})
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@item_router.put("/items/{id}", response_model=ItemResponse)
def update_item(id: int, item_in: ItemUpdate, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    for key, value in item_in.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@item_router.delete("/items/{id}", status_code=204)
def delete_item(id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    db.delete(item)
    db.commit()
