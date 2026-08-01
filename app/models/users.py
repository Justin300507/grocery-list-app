import builtins
from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = 'users'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    username = Column(String, nullable=False)

    hashed_password = Column(String, nullable=True)
    @builtins.property
    def grocery_lists(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None:
            return []
        from app.models.grocery_lists import GroceryList
        return _sess.query(GroceryList).filter(GroceryList.user_id == self.id).all()
