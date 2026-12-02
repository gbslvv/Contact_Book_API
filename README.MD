# Contact Book REST API

## Description

This project is a REST API that allows users to create, view, update, and delete contacts.

It was built using Python, FastAPI, and SQLite as my first backend project to practice and strengthen my programming skills.

As a beginner backend developer, I developed this project with guidance from ChatGPT, which helped me better understand REST APIs, SQL databases, CRUD operations, and backend development concepts.

The goal of this project was to gain hands-on experience building a functional backend application and establish a foundation for more advanced projects. 

## Technologies

- **Python** — The programming language used to build the backend.

- **FastAPI** — A Python web framework used to create REST API endpoints and handle HTTP requests.

- **SQLite** — A lightweight relational database used to store and manage contacts permanently.

- **Pydantic** — Used to validate incoming data and ensure contact information follows the required structure.

- **pytest** — A Python testing framework used to write and run automated tests for the API.

## Features

- Create new contacts with a name and phone number.
- Retrieve all saved contacts.
- Retrieve a specific contact by its ID.
- Update an existing contact's information.
- Delete contacts from the database.
- Validate contact information using Pydantic.
- Handle invalid requests and missing contacts with appropriate HTTP error responses.
- Run automated API tests using pytest.

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/gbslvv/Contact_Book_API.git
cd Contact_Book_API
```

### 2. Install dependencies

Make sure Python is installed, then run:

```bash
python -m pip install -r requirements.txt
```

### 3. Initialize the database

Run the database setup script to create the SQLite database and contacts table:

```bash
python database.py
```

### 4. Start the API server

```bash
python -m uvicorn main:app --reload
```

### 5. Access the API documentation

Once the server is running, open:

http://127.0.0.1:8000/docs

FastAPI provides an interactive Swagger UI where you can test all the API endpoints.


## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check whether the API is running. |
| GET | `/contacts` | Retrieve all contacts. |
| GET | `/contacts/{contact_id}` | Retrieve a specific contact by ID. |
| POST | `/contacts` | Create a new contact. |
| PUT | `/contacts/{contact_id}` | Update an existing contact. |
| DELETE | `/contacts/{contact_id}` | Delete a contact. |

### Example: Create a Contact

Send a POST request to `/contacts` with the following JSON:

```json
{
  "name": "Gabriel",
  "phone": "0791234567"
}
```

The API returns a response containing a success message and the new contact's ID.

## Testing

This project includes automated tests written using pytest and FastAPI's TestClient.

The tests cover:

- API health check.
- Retrieving all contacts.
- Creating a new contact using a temporary SQLite database.
- Rejecting invalid contact information with HTTP 422.

To run the tests, execute:

```bash
python -m pytest -v
```

All four automated tests passed successfully during development.