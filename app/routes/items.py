from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.item import ItemCreate
from app.schemas.item import ItemResponse
from app.services.item_service import *
from app.core.database import get_db
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/items")

@router.post("/", response_model=ItemResponse)
def create(data: ItemCreate, db: Session = Depends(get_db), user = Depends(get_current_user)):
    return create_item(db, user.id, data)

@router.get("/", response_model=list[ItemResponse])
def read(db: Session = Depends(get_db), user = Depends(get_current_user)):
    return get_items(db, user.id)

@router.put("/{item_id}", response_model=ItemResponse)
def update(item_id: int, data: ItemCreate, db: Session = Depends(get_db), user = Depends(get_current_user)):
    item = update_item(db, item_id, user.id, data)
    if not item:
        raise HTTPException(404, "Not found")
    return item

@router.delete("/{item_id}")
def delete(item_id: int, db: Session = Depends(get_db), user = Depends(get_current_user)):
    if not delete_item(db, item_id, user.id):
        raise HTTPException(404, "Not found")
    return {"message": "Deleted"}
