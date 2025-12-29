# Auth Backend System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-1.4%2B-red?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A robust, high-performance authentication backend API built with **FastAPI** and **SQLAlchemy**. This project provides a solid foundation for user management, secure authentication, and administrative controls.

## 🚀 Features

*   **Secure Authentication**: User registration and login with hashed passwords (Bcrypt).
*   **Role-Based Access**: Distinct route handlers for Users and Admins.
*   **Database Integration**: SQLite database managed via SQLAlchemy ORM (easily scalable to PostgreSQL).
*   **Modern API**: Fully typed Python codebase with automatic Swagger/OpenAPI documentation.
*   **Testing**: Integrated test suite using `pytest` and `TestClient`.

## 🛠️ Tech Stack

*   **Framework**: FastAPI
*   **Database**: SQLite (via SQLAlchemy)
*   **Security**: Passlib (Bcrypt)
*   **Testing**: Pytest

## 📂 Project Structure

```text
auth-backend-fastapi/
├── app/
│   ├── routes/          # API Route handlers (auth, users, admin)
│   ├── database.py      # Database connection and session handling
│   ├── main.py          # Application entry point
│   └── security.py      # Password hashing and verification utilities
├── tests/               # Test suite
└── README.md
```

## ⚡ Getting Started

Follow these steps to set up the project locally.

### Prerequisites

*   Python 3.8 or higher
*   pip

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/auth-backend-fastapi.git
    cd auth-backend-fastapi
    ```

2.  **Create a virtual environment**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install fastapi uvicorn sqlalchemy passlib[bcrypt] pytest requests multipart
    ```

4.  **Run the application**
    ```bash
    uvicorn app.main:app --reload
    ```

The API will be available at `http://127.0.0.1:8000`.

## 📖 API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, visit:

*   **Swagger UI**: http://127.0.0.1:8000/docs
*   **ReDoc**: http://127.0.0.1:8000/redoc

## 🧪 Running Tests

To run the test suite, ensure you are in the root directory and run:

```bash
pytest
```
