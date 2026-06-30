from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": False
    }
]

@app.get("/books/available")
def get_available_books():
    available_books = [book for book in books if book["is_available"] == True]
    return available_books

@app.get("/books/borrowed")
def get_borrowed_books():
    borrowed_books = [book for book in books if book["is_available"] == False]
    return borrowed_books