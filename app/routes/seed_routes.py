from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.models.grocery_lists import GroceryList
from app.models.items import Item
from sqlalchemy.exc import IntegrityError

seed_router = APIRouter()

@seed_router.post("/seed")
def seed_data(db: Session = Depends(get_db)):
    # Seed Users
    users = [
        User(username="alexchen"),
        User(username="mariagarcia"),
        User(username="jameskim"),
        User(username="emilyjohnson"),
        User(username="robertbrown")
    ]
    for user in users:
        try:
            db.add(user)
            db.commit()
            db.refresh(user)
        except IntegrityError:
            db.rollback()  # Skip if user already exists

    # Seed Grocery Lists
    grocery_lists = [
        GroceryList(title="Weekly Groceries", user_id=1),
        GroceryList(title="Party Supplies", user_id=2),
        GroceryList(title="Monthly Essentials", user_id=3),
        GroceryList(title="Holiday Shopping", user_id=4),
        GroceryList(title="Camping Gear", user_id=5)
    ]
    for grocery_list in grocery_lists:
        try:
            db.add(grocery_list)
            db.commit()
            db.refresh(grocery_list)
        except IntegrityError:
            db.rollback()  # Skip if grocery list already exists

    # Seed Items
    items = [
        Item(name="Milk", quantity=2, grocery_list_id=1),
        Item(name="Eggs", quantity=12, grocery_list_id=1),
        Item(name="Bread", quantity=1, grocery_list_id=1),
        Item(name="Chips", quantity=3, grocery_list_id=2),
        Item(name="Soda", quantity=6, grocery_list_id=2)
    ]
    for item in items:
        try:
            db.add(item)
            db.commit()
            db.refresh(item)
        except IntegrityError:
            db.rollback()  # Skip if item already exists

    return {"message": "Seed data inserted successfully."}