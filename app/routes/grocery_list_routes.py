from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.grocery_lists import GroceryList
from app.schemas.grocery_list import GroceryListCreate, GroceryListResponse
from app.utils.auth import get_current_user

grocery_list_router = APIRouter()

@grocery_list_router.get('/grocery_lists', response_model=list[GroceryListResponse])
def get_grocery_lists(search: str = '', user_id: int = None, db: Session = Depends(get_db)):
    query = db.query(GroceryList)
    if search:
        query = query.filter(GroceryList.title.ilike(f'%{search}%'))
    if user_id:
        query = query.filter(GroceryList.user_id == user_id)
    grocery_lists = query.all()
    return grocery_lists

@grocery_list_router.post('/grocery_lists', response_model=GroceryListResponse)
def create_grocery_list(grocery_list: GroceryListCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    db_grocery_list = GroceryList(title=grocery_list.title)
    db_grocery_list.user_id = current_user.id
    db.add(db_grocery_list)
    db.commit()
    db.refresh(db_grocery_list)
    return db_grocery_list

@grocery_list_router.get('/grocery_lists/{id}', response_model=GroceryListResponse)
def get_grocery_list(id: int, db: Session = Depends(get_db)):
    grocery_list = db.query(GroceryList).filter(GroceryList.id == id).first()
    if not grocery_list:
        raise HTTPException(status_code=404, detail='Grocery list not found')
    return grocery_list

@grocery_list_router.put('/grocery_lists/{id}', response_model=GroceryListResponse)
def update_grocery_list(id: int, grocery_list: GroceryListCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    db_grocery_list = db.query(GroceryList).filter(GroceryList.id == id, GroceryList.user_id == current_user.id).first()
    if not db_grocery_list:
        raise HTTPException(status_code=404, detail='Grocery list not found')
    if grocery_list.title is not None:
        db_grocery_list.title = grocery_list.title
    db.commit()
    db.refresh(db_grocery_list)
    return db_grocery_list

@grocery_list_router.delete('/grocery_lists/{id}')
def delete_grocery_list(id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    db_grocery_list = db.query(GroceryList).filter(GroceryList.id == id, GroceryList.user_id == current_user.id).first()
    if not db_grocery_list:
        raise HTTPException(status_code=404, detail='Grocery list not found')
    db.delete(db_grocery_list)
    db.commit()
    return {'detail': 'Grocery list deleted successfully'}