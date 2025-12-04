from fastapi import FastAPI
from typing import Optional
from routers import user, order,product,book

app = FastAPI(
    title= "Learning FastAPI",
    version="1.0.0",
)


# Static Routes
@app.get("/")
def root():
    return {"message": "FastAPI application is working!"}



app.include_router(user.router)
app.include_router(order.router)
app.include_router(product.router)
app.include_router(book.router)






# @app.get("/greet")
# def greet():
#     return {"message": "Hello Progression Student"}

# @app.get("/home")
# def home():
#     return {"message": "Welcome to home"}

