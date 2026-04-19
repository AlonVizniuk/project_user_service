# User Service

## Overview

The User Service is responsible for managing all system users in the Polls System backend.

Each user contains:

* unique id
* first name
* last name
* email
* age
* address
* joining date
* registration status (`is_registered`)

This service supports full CRUD operations for users and communicates with the Poll Service when a user is deleted, so that all of that user's poll answers are removed as well.

## Tech Stack

* Python
* FastAPI
* MySQL
* Docker Compose

## Requirements

- Python 3.10+
- Docker Desktop installed
- MySQL container running through Docker Compose

## Project Structure

```text
project_user_service/
│ main.py
│ requirements.txt
│ docker-compose.yaml
├── controller/
├── service/
├── repository/
├── model/
├── config/
```

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start MySQL with Docker

```bash
docker compose up -d
```

### 3. Run the FastAPI server

```bash
uvicorn main:app --reload
```

By default, the service runs on:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Configuration

Database and service configuration is defined in:

```text
config/config.py
```

Important values:

* MySQL host: `localhost`
* MySQL port: `3306`
* Database name: `main`
* Poll Service base URL: `http://localhost:8081`

## API Endpoints

### Create User

```http
POST http://127.0.0.1:8000/user/
```

Example body:

```json
{
  "first_name": "Alon",
  "last_name": "Vizniuk",
  "email": "alon@test.com",
  "age": 24,
  "address": "Rishon LeZion"
}
```

### Get All Users

```http
GET http://127.0.0.1:8000/user/
```

### Get User By ID

```http
GET http://127.0.0.1:8000/user/{user_id}
```

### Update User

```http
PUT http://127.0.0.1:8000/user/{user_id}
```

Example body:

```json
{
  "first_name": "Alon",
  "last_name": "Vizniuk",
  "email": "alon@test.com",
  "age": 25,
  "address": "Tel Aviv"
}
```

### Toggle Registration Status

```http
POST http://127.0.0.1:8000/user/registration/{user_id}
```

This endpoint toggles the user's registration state:

* `false -> true` means register
* `true -> false` means unregister

This design was chosen to avoid duplicated logic for separate register/unregister endpoints.

### Delete User

```http
DELETE http://127.0.0.1:8000/user/{user_id}
```

When a user is deleted:

1. the User Service calls the Poll Service
2. all answers belonging to that user are deleted
3. the user is then removed from the User Service database

## Business Rules

* Only registered users are allowed to answer poll questions
* Each user can be registered or unregistered
* If a user is deleted, all of their poll answers are deleted as well through communication with the Poll Service

## Notes

* The User Service communicates with the Poll Service using HTTP
* The Poll Service base URL is configured in `config/config.py`
* Validation is handled using FastAPI and Pydantic models

## Error Handling

The API returns meaningful HTTP status codes, for example:

- `200 OK` - successful request
- `201 Created` - resource created successfully
- `400 Bad Request` - invalid input or business rule violation
- `404 Not Found` - requested user was not found
- `503 Service Unavailable` - dependent service is unavailable

## Main Flow to Test in Postman

1. Create a user
2. Get the created user
3. Update the user
4. Toggle registration
5. Delete the user
6. Verify that the user's answers were deleted from the Poll Service
