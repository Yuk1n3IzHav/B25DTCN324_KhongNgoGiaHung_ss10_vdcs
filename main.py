from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import InventoryCreate, InventoryResponse
from user_service import create_inventory

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/inventories", response_model=InventoryResponse, status_code=201)
def create(data: InventoryCreate, db: Session = Depends(get_db)):
    return create_inventory(data, db)