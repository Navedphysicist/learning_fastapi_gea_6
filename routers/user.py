from fastapi import APIRouter


router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/all")
def get_all_users():
    return {
        "message": "All users"
    }
    
@router.get("{username}/post/{post_id}")
def get_post(username:str, post_id:int):
    return {"message": f"Post {post_id} by user {username}"} 


@router.get("/{username}")
def get_user(username:str):
    return {
        "message": f"User profile for {username}"
    }
  

