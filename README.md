# Product Management System

A full-stack web application designed to manage products
using Python, FastAPI, React.js and MySQL.

## Features

- Add new products
- View all products
- Update product details
- Delete products
- RESTful API integration
- Request validation using Pydantic
- Database integration using SQLAlchemy ORM

## Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy ORM
- Pydantic
- Uvicorn

### Frontend
- React.js
- JavaScript
- HTML
- CSS

### Database
- MySQL

## Installation and Setup

### Backend Setup

1. Navigate to the backend folder:

   `cd backend`

2. Create a virtual environment:

   `python -m venv myenv`

3. Activate the virtual environment:

   `.\myenv\Scripts\Activate.ps1`

4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Configure your MySQL database credentials.

6. Run the backend server:

   `python -m uvicorn main:app --reload`

### Frontend Setup

1. Navigate to the frontend folder:

   `cd frontend`

2. Install dependencies:

   `npm install`

3. Start the frontend:

   `npm run dev`

## API Documentation

Swagger UI: http://127.0.0.1:8000/docs

## Author

Aditya Khot

GitHub: https://github.com/Aditya-0823