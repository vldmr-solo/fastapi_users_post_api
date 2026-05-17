# FastAPI Users Posts API

Simple backend API built with FastAPI.

## Features

- Users API
- Posts API
- User posts relationship
- CRUD operations

---

## Tech Stack

- Python
- FastAPI
- Pydentic

---

## Run project

'''bash
uvicorn main:app --reload
'''

---

## Endpoints

### Users

GET /users
GET /users/{id}
GET /users/{id}/posts

---

### Posts

GET /posts
GET /posts/{id}
POST /posts

---

## Project Structure

project/

|-- main.py
|-- data.py
|-- models.py
|-- routes/
|   |-- users.py
|   |-- posts.py

---

## Status

Learning backend development with FastAPI.