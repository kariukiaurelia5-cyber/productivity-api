# Productivity API

## Description

This is a Flask-based RESTful API that provides user authentication and a user-owned resource (Notes). The API allows users to register, log in, and perform CRUD operations on their own notes. Authentication is handled using JSON Web Tokens (JWT), and access control ensures that users can only interact with their own data.

---

## Features

* User registration and login
* Password hashing using Flask-Bcrypt
* JWT-based authentication
* Protected routes
* Full CRUD operations for notes
* Pagination for retrieving notes
* User-specific data access control

---

## Technologies Used

* Python 3
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Flask-Bcrypt
* Flask-JWT-Extended
* SQLite

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/productivity-api.git
cd productivity-api
```

2. Create and activate virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Database Setup

Run migrations:

```bash
export FLASK_APP=app.py
flask db upgrade
```

(Optional: If migrations are not initialized)

```bash
flask db init
flask db migrate -m "initial"
flask db upgrade
```

---

## Seeding the Database

```bash
python seed.py
```

---

## Running the Application

```bash
python app.py
```

The server will run on:

```
http://127.0.0.1:5000
```

---

## Authentication

Authentication is handled using JWT.

After logging in, include the token in all protected requests:

```
Authorization: Bearer <your_token>
```

---

## API Endpoints

### Auth Routes

#### POST /signup

Register a new user

Request body:

```json
{
  "username": "example",
  "password": "1234"
}
```

---

#### POST /login

Login user and receive JWT token

Request body:

```json
{
  "username": "example",
  "password": "1234"
}
```

Response:

```json
{
  "access_token": "your_token"
}
```

---

### Notes Routes (Protected)

#### GET /notes?page=1

Get paginated notes for the logged-in user

---

#### POST /notes

Create a new note

Request body:

```json
{
  "title": "Note title",
  "content": "Note content"
}
```

---

#### PATCH /notes/

Update a note

---

#### DELETE /notes/

Delete a note

---

## Access Control

* All note routes require authentication
* Users can only access, update, or delete their own notes
* Unauthorized access returns appropriate error responses

---

## Project Structure

```
productivity-api/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── controllers.py
│   ├── routes.py
│   ├── extensions.py
│
├── migrations/
├── seed.py
├── app.py
├── requirements.txt
└── README.md
```

---

## Testing

You can test the API using Postman or any API client by following this flow:

1. Register a user
2. Log in to receive a token
3. Use the token to access protected routes

---

## Author

Aurelia Kariuki
