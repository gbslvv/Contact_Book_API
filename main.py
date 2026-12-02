from fastapi import FastAPI, HTTPException
import sqlite3
from pydantic import BaseModel, Field, field_validator 


app = FastAPI()

DATABASE_NAME = "contacts.db"

class Contact(BaseModel):
    name: str = Field(min_length=1)
    phone: str = Field(min_length=1)
    @field_validator("name","phone", mode="before")
    @classmethod 

    def clean_name(cls,value):
        if isinstance(value,str):
           value = value.strip()
        return value 


@app.get("/")

def home():
    return {"message" : "API is running!"}

@app.get("/contacts")

def get_contacts():
 connection = sqlite3.connect(DATABASE_NAME)
 try:
    cursor = connection.cursor()
 
    cursor.execute("SELECT * FROM contacts ")

    rows = cursor.fetchall()
    contacts_list = []

    for row in rows:
        contact = {"id": row[0],
                   "name": row[1],
                   "phone": row[2]}
        contacts_list.append(contact)
    return contacts_list
 finally:
    connection.close()



@app.post("/contacts")

def create_contact(contact: Contact):
 connection = sqlite3.connect(DATABASE_NAME)
 try: 
    cursor = connection.cursor()

    cursor.execute(""" INSERT INTO contacts(name,phone)
    VALUES (?,?)""",
    (contact.name,contact.phone))

    new_id = cursor.lastrowid

    connection.commit()

    return {
        "message": "Contact created successfully!",
        "id": new_id
    }
 finally: 
     connection.close()


@app.get("/contacts/{contact_id}")
def get_contact(contact_id: int): 
 connection = sqlite3.connect(DATABASE_NAME)
 try: 
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM contacts
    WHERE id = ? """,
            (contact_id,))

    row = cursor.fetchone()
    

    if row is None:
        raise HTTPException(status_code=404, detail="Contact not found")

    return {"id": row[0], "name": row[1], "phone": row[2]}

 finally:
    connection.close()


@app.put("/contacts/{contact_id}")
def update_contact(contact_id:int, contact: Contact):

  connection = sqlite3.connect(DATABASE_NAME)
  try: 
    cursor = connection.cursor()

    cursor.execute("""UPDATE contacts SET name = ?, phone = ? 
     WHERE id = ? """,
     (contact.name,contact.phone, contact_id))  
    
    updated_rows = cursor.rowcount
    connection.commit()

    if updated_rows > 0 : 
        return{"message" : "Contact was updated!"}
    else:
        raise HTTPException(status_code=404, detail="Contact not found")
    
        
  finally: 
        connection.close()
    

@app.delete("/contacts/{contact_id}")
def delete_contact(contact_id: int):
 connection = sqlite3.connect(DATABASE_NAME)
 try:
    cursor = connection.cursor()

    cursor.execute("""DELETE  FROM contacts
    WHERE id = ? """,
    (contact_id,))

    deleted_rows = cursor.rowcount
    connection.commit()

    if deleted_rows > 0 :
        return {"message": "Contact was deleted ! "}
    else:
        raise HTTPException(status_code=404, detail="Contact not found")

 finally:
      connection.close()