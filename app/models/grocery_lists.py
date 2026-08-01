import builtins
from sqlalchemy import Column, Integer, Text, ForeignKey
from app.database import Base

class GroceryList(Base):
    __tablename__ = 'grocery_lists'
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(Text, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)

    @builtins.property
    def items(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None:
            return []
        from app.models.items import Item
        return _sess.query(Item).filter(Item.grocery_list_id == self.id).all()

    @builtins.property
    def user(self):
        from sqlalchemy import inspect as _sa_inspect
        _sess = _sa_inspect(self).session
        if _sess is None or self.user_id is None:
            return None
        from app.models.users import User
        return _sess.query(User).get(self.user_id)
