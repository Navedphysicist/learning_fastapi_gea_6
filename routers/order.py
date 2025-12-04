from fastapi import APIRouter
from typing import Optional
from pydantic import BaseModel


router = APIRouter(
    prefix="/orders",
    tags=["orders"]
)


@router.get("/orders/{order_id}")
def get_order_price(
    order_id: int,
    total: Optional[float] = 0.00, 
    coupon : Optional[str] = None
):
    if coupon:
        discount_percent = 10
        final_price = total - (total * discount_percent / 100)
        return {
            "order_id": order_id,
            "total": total,
            "discount_applied": True,
            "final_price": final_price
        }
          
    else:
        return {
            "order_id": order_id,
            "total": total,
            "discount_applied": False,
            "final_price": total
        }
        
     
     
class OrderModel(BaseModel):
    order_id : int
    item_name : str
    quantity: int
    price_per_item: float 
        
        
@router.post("/new")
def create_order(order:OrderModel):
    total = order.quantity * order.price_per_item
    return {
           "message": "Order created!",
            "order_summary": {
                 "order_id": order.order_id,
                 "item": order.item_name,
                  "total_amount": total
            }
       }
        
        
        
# client send this data
# {
#     "order_id": 101,
#     "item_name": "Wireless Mouse",
#     "quantity": 2,
#     "price_per_item": 599.0
# }

# # server send this data
# {
#     "message": "Order created!",
#     "order_summary": {
#         "order_id": 101,
#         "item": "Wireless Mouse",
#         "total_amount": 1198.0
#     }
# }
