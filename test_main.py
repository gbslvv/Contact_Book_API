from fastapi.testclient import TestClient
from main import app 
import main 
import sqlite3

client = TestClient(app)

def test_home():

    response = client.get("/")
    assert response.status_code == 200 
    assert response.json() == {"message": "API is running!"}

def test_get_contacts():
    response = client.get("/contacts")
    assert response.status_code == 200
    assert isinstance(response.json(),list)


def test_create_contact (tmp_path,monkeypatch):
    test_db = tmp_path / "test_contacts.db"

    connection = sqlite3.connect(test_db)
    cursor = connection.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS contacts(
 id  INTEGER PRIMARY KEY ,
 name TEXT NOT NULL ,
 phone  TEXT NOT NULL)
              """ )
    connection.commit()

    connection.close()

    monkeypatch.setattr(main,"DATABASE_NAME", str(test_db))

    contact_data = {
        "name": "Gabriel",
        "phone": "079123456"
    }

    response = client.post("/contacts", json=contact_data)

    assert response.status_code == 200
    assert response.json()["id"] == 1



def test_invalid_contact():

    contact_data = {
        "name": "",
        "phone": "0791234567"
    }

    response = client.post("/contacts",json=contact_data)

    assert response.status_code == 422

