from fastapi import FastAPI
from typing import Optional

app = FastAPI(
    title= "Learning FastAPI",
    version="1.0.0",
)

# Static Routes
@app.get("/")
def read_root():
    return {"message": "Hello World!"}

@app.get("/greet")
def greet():
    return {"message": "Hello Progression Student"}

@app.get("/home")
def home():
    return {"message": "Welcome to home"}


@app.get("/users/all")
def get_all_users():
    return {
        "message": "All users"
    }
    
@app.get("/users/{username}")
def get_user(username:str):
    return {
        "message": f"User profile for {username}"
    }
  

    
@app.get("/user/{username}/post/{post_id}")
def get_post(username:str, post_id:int):
    return {"message": f"Post {post_id} by user {username}"}


@app.get("/products")
def get_products(
    category: Optional[str] = None,
    page: int = 1
):
    return {
        "message": f"Fetching products in category {category} on page {page}"
    }
    
    
@app.get("/products/search")
def search_products(
    category: Optional[str] = None,
    sort_by : Optional[str] = "price",
    order : Optional[str] = "asc"
):
    return {
        "message" : f"Fetching products in category {category} , sorted by {sort_by} in {order} order"
    }
    

@app.get("/orders/{order_id}")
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
        