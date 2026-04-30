# 📚 Book Management API (FastAPI)

This project is part of **Project 1** from my Backend Development internship at DecodeLabs.

It is a simple **stateless REST API** built using FastAPI that performs CRUD operations on a collection of books. The goal of this project is to demonstrate core backend fundamentals such as routing, HTTP methods, and structured JSON responses.

---

## 🚀 Features

- Retrieve all books (with optional limit)
- Get a single book by ID
- Add a new book
- Update an existing book
- Delete a book
- Structured JSON responses
- Proper HTTP status codes and error handling

---

## 🛠️ Tech Stack

- Python  
- FastAPI  
- Uvicorn  
- Pydantic  

---

## 📂 Project Structure
├── main.py
└── README.md

---

## ▶️ How to run the project

### 1. Clone the repository
```bash
git clone https://github.com/Global-Wonder/Decodelabs-Projects.git
cd Decodelabs-Projects
```

### 2. Create a virtual environment (optional but recommended)
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies
```bash
pip install fastapi uvicorn
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

## Testing the API
http://127.0.0.1:8000/docs

## Key Concepts Learned
- REST API design
- Stateless communication
- HTTP methods(GET,POST,PUT,DELETE)
- Routing and parameter handling
- JSON data formatting

## 📌 Author
Emmanuel Weyttey

## 📜 License
This project is for educational purposes.