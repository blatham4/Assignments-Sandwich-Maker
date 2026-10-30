from fastapi import FastAPI, HTTPException, status
from models.db import db
from models.models import Sheep

app = FastAPI()

@app.get("/sheep/{id}", response_model=Sheep)
def read_sheep(id: int):
    return db.get_sheep(id)

@app.post("/sheep/", response_model=Sheep, status_code=status.HTTP_201_CREATED)
def add_sheep(sheep: Sheep):
    if sheep.id in db.data:
        raise HTTPException(status_code=400, detail="Sheep with this ID already exists")

    db.data[sheep.id] = sheep
    return sheep

#Read all the sheep
@app.get("/sheep", response_model=list[Sheep], status_code=status.HTTP_200_OK)
def read_all_sheep():
    return list(db.values())

#update the sheep
@app.put("/sheep/{sheep_id}", response_model=Sheep, status_code=status.HTTP_200_OK)
def update_sheep(sheep_id: int, sheep: Sheep):
    if sheep_id not in db:
        raise HTTPException(status_code=404, detail="Sheep not found")
    db[sheep_id] = sheep
    return sheep

#delete sheep
@app.delete("/sheep/{sheep_id}", status_code=status.HTTP_200_OK)
def delete_sheep(sheep_id: int):
    if sheep_id not in db:
        raise HTTPException(status_code=404, detail="Sheep not found")
    del db[sheep_id]
    return {"message": "Sheep deleted successfully"}