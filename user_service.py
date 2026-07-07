from fastapi import HTTPException
from sqlalchemy.orm import Session

from model import InventoryModel
from schemas import InventoryCreate


def create_inventory(data: InventoryCreate, db: Session):
    inventory = (
        db.query(InventoryModel)
        .filter(InventoryModel.warehouse_code == data.warehouse_code)
        .first()
    )

    if inventory:
        raise HTTPException(
            status_code=400,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )

    new_inventory = InventoryModel(
        warehouse_code=data.warehouse_code,
        location=data.location
    )

    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return new_inventory