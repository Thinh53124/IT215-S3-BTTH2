from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title= "Xử lý danh sách sách theo trạng thái",
    description= "Trả về danh sách theo trạng thái"
)


class Book(BaseModel):
    id: int
    title: str
    author: str
    category: str
    year: int
    is_available: bool


books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    }
]


@app.get("/books/available", response_model=list[Book])
def available_books():
    available_books = []

    for book in books:
        if book["is_available"] == True:
            available_books.append(book)

    return available_books


@app.get("/books/borrowed", response_model=list[Book])
def borrowed_books():
    borrowed_books = []

    for book in books:
        if book["is_available"] == False:
            borrowed_books.append(book)

    return borrowed_books