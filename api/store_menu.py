from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import StoreMenu
from mysite.database.schema import StoreMenuInputSchema, StoreMenuOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


store_menu_router = APIRouter(prefix='/store_menu')

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@store_menu_router.post('/', response_model=StoreMenuOutSchema)
async def create_user(user: StoreMenuInputSchema, db: Session = Depends(get_db)):
    store_menu_db = StoreMenu(**user.dict())
    db.add(store_menu_db)
    db.commit()
    db.refresh(store_menu_db)
    return store_menu_db

@store_menu_router.get('/', response_model=List[StoreMenuOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(StoreMenu).all()

@store_menu_router.get('/{store_menu_id}', response_model=StoreMenuOutSchema)
async def detail_user(store_menu_id: int, db: Session = Depends(get_db)):
    store_menu_db = db.query(StoreMenu).filter(StoreMenu.id==store_menu_id).first()
    if not store_menu_db:
        raise HTTPException(detail='error', status_code=400)



    return store_menu_db

@store_menu_router.put('/{store_menu_id}', response_model=dict)
async def update_user(store_menu_id: int,user:StoreMenuInputSchema,
                          db: Session = Depends(get_db)):
    store_menu_db = db.query(StoreMenu).filter(StoreMenu.id == store_menu_id).first()
    if not user:
        raise HTTPException(detail='error', status_code=400)

    for store_menu_key, store_menu_value in user.dict().items():
        setattr(store_menu_db, store_menu_key, store_menu_value)
    db.commit()
    db.refresh(store_menu_db)
    return {'message': 'update'}


@store_menu_router.delete('/{store_menu_id}', response_model=dict)
async def delete_user(store_menu_id: int, db: Session = Depends(get_db)):
    store_menu_db = db.query(StoreMenu).filter(StoreMenu.id == store_menu_id).first()
    if not store_menu_db:
        raise HTTPException(detail='error', status_code=400)
    db.delete(store_menu_db)
    db.commit()
    return {'message': 'succes'}