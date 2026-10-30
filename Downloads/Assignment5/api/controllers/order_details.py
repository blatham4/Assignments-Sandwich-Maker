from fastapi import Response, status
from sqlalchemy.orm import Session

from ..models import models


# CREATE an order detail
def create(db: Session, order_detail):
    db_item = models.OrderDetail(order_id=order_detail.order_id, sandwich_id=order_detail.sandwich_id, amount=order_detail.amount)

    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# READ all order details
def read_all(db: Session):
    return db.query(models.OrderDetail).all()


# READ one order detail
def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()


# UPDATE an order detail
def update(db: Session, order_detail_id: int, order_detail):
    db_item = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)

    update_data = order_detail.model_dump(exclude_unset=True)

    if update_data:
        db_item.update(update_data, synchronize_session=False)
        db.commit()

    return read_one(db, order_detail_id=order_detail_id)


# DELETE an order detail
def delete(db: Session, order_detail_id: int):
    db_item = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)

    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)