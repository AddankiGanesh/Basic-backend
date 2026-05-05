from sqlalchemy.orm import Session
from app.models.items import Item

def create_item(db: Session, user_id, data):
    item = Item(**data.dict(), owner_id=user_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_items(db: Session, user_id):
    return db.query(Item).filter(Item.owner_id == user_id).all()

def update_item(db: Session, item_id, user_id, data):
    item = db.query(Item).filter(Item.id == item_id, Item.owner_id == user_id).first()
    if not item:
        return None
    item.title = data.title
    item.description = data.description
    db.commit()
    return item

def delete_item(db: Session, item_id, user_id):
    item = db.query(Item).filter(Item.id == item_id, Item.owner_id == user_id).first()
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True
