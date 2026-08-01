import builtins
from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Item(Base):
    __tablename__ = 'items'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    grocery_list_id = Column(Integer, ForeignKey('grocery_lists.id'), nullable=False)

    @builtins.property
    def grocery_list(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.grocery_list_id is None:
            return None
        from app.models.grocery_lists import GroceryList
        return _sess.query(GroceryList).get(self.grocery_list_id)
