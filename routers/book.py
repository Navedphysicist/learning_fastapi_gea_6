from fastapi import APIRouter
from typing import Optional
from pydantic import BaseModel


router = APIRouter(
    prefix="/books",
    tags=["books"]
)

class BookModel(BaseModel):
    title: str
    author : str
    price: float
    in_stock: Optional[bool] = True
    
    
@router.post("/new")
def create_book(book: BookModel):
    return {
        "message": "Book Added Successfully",
        "title": book.title,
        "author": book.author,
        "price" : book.price
    }