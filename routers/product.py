from fastapi import APIRouter
from typing import Optional
from pydantic import BaseModel


router = APIRouter(
    prefix="/products",
    tags=["products"]
)

class ProductModel(BaseModel):
    product_name:str
    quantity : int
    price : float

@router.get("")
def get_products(
    category: Optional[str] = None,
    page: int = 1
):
    return {
        "message": f"Fetching products in category {category} on page {page}"
    }
    
@router.get("/search")
def search_products(
    category: Optional[str] = None,
    sort_by : Optional[str] = "price",
    order : Optional[str] = "asc"
):
    return {
        "message" : f"Fetching products in category {category} , sorted by {sort_by} in {order} order"
    }
    
@router.post("/{product_id}")
def create_product(
    product_id: int, #path
    confirmed:Optional[bool] = False,  # query
    product:ProductModel = None # body
    ):
    total = product.quantity * product.price
    
    return {
        "messaage": "Product added successfully",
        "product_id": product_id,
        "confirmed": confirmed,
        "product_details": product
    }