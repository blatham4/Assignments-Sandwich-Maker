from fastapi import Response, status
from sqlalchemy.orm import Session

from ..models import models


# CREATE a resource
def create(db: Session, resource):
    db_item = models.Resource(item=resource.item,amount=resource.amount)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# READ all resources
def read_all(db: Session):
    return db.query(models.Resource).all()


# READ one resource
def read_one(db: Session, resource_id: int):
    return db.query(models.Resource).filter(models.Resource.id == resource_id).first()


# UPDATE a resource
def update(db: Session, resource_id: int, resource):
    db_item = db.query(models.Resource).filter(models.Resource.id == resource_id)
    update_data = resource.model_dump(exclude_unset=True)

    if update_data:
        db_item.update(update_data,synchronize_session=False)
        db.commit()
    return read_one(db, resource_id=resource_id)


# DELETE a resource
def delete(db: Session, resource_id: int):
    db_item = db.query(models.Resource).filter(models.Resource.id == resource_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)