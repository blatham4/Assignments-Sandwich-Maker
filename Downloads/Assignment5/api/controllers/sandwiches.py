from fastapi import Response, status
from sqlalchemy.orm import Session

from ..models import models


# CREATE a sandwich
def create(db: Session, sandwich):
    db_item = models.Sandwich(sandwich_name=sandwich.sandwich_name,price=sandwich.price)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# READ all sandwiches
def read_all(db: Session):
    return db.query(models.Sandwich).all()


# READ one sandwich
def read_one(db: Session, sandwich_id: int):
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()

# UPDATE a sandwich
def update(db: Session, sandwich_id: int, sandwich):
    db_item = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    update_data = sandwich.model_dump(exclude_unset=True)

    if update_data:
        db_item.update(update_data, synchronize_session=False)
        db.commit()
    return read_one(db, sandwich_id=sandwich_id)


# DELETE a sandwich
def delete(db: Session, sandwich_id: int):
    db_item = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)