from fastapi import APIRouter
from typing import Optional


router = APIRouter(
    prefix="/products",
    tags=["products"]
)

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
    
