from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200

    assert response.json()=={
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    #TODO: prepare the new sheep data in a dictionary format

    new_sheep_data = {
        "id": 7,
        "name": "Babydoll",
        "breed": "Babydoll Southdown",
        "sex": "ewe"
    }

    #TODO: Send a POST request to the endpoint "/sheep" with the new sheep data
    # Arguments should be your endpoint and new sheep data
    response = client.post("/sheep", json=new_sheep_data)

    #TODO: Assert that teh response status code is 201 (Created)
    assert response.status_code == 201

    #TODO: Assert that the response JSON matches the new sheep data
    assert response.json() == new_sheep_data

    #TODO: verify that the sheep was actually added to the database by retrieving the new sheep by ID.
    # include an assert statement to see if the new sheep data can be retrieved.
    get_response=client.get(f"/sheep/{new_sheep_data['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == new_sheep_data

#test read all sheep
def test_read_all_sheep():
    response = client.get("/sheep")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

#test update sheep
def test_update_sheep():
    updated_sheep = {
        "id": 1,
        "name": "Updated Spice",
        "breed": "Suffolk",
        "sex": "ewe"
    }
    response = client.put("/sheep/1", json=updated_sheep)
    assert response.status_code == 200
    assert response.json() == updated_sheep

    #update with GET
    get_response = client.get("/sheep/1")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "Updated Spice"

#test delete sheep
def test_delete_sheep():
    response = client.delete("/sheep/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Sheep deleted successfully"}

    # Verify that sheep no longer exists
    get_response = client.get("/sheep/1")
    assert get_response.status_code == 404
