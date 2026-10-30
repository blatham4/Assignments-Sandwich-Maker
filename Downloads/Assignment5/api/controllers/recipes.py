from fastapi import Response, status
from sqlalchemy.orm import Session

from ..models import models


# CREATE a recipe
def create(db: Session, recipe):
    db_item = models.Recipe(sandwich_id=recipe.sandwich_id, resource_id=recipe.resource_id, amount=recipe.amount)

    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


# READ all recipes
def read_all(db: Session):
    return db.query(models.Recipe).all()


# READ one recipe
def read_one(db: Session, recipe_id: int):
    return db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()


# UPDATE a recipe
def update(db: Session, recipe_id: int, recipe):
    db_item = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    update_data = recipe.model_dump(exclude_unset=True)

    if update_data:
        db_item.update(update_data,synchronize_session=False)
        db.commit()
    return read_one(db, recipe_id=recipe_id)


# DELETE a recipe
def delete(db: Session, recipe_id: int):
    db_item = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    db_item.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)