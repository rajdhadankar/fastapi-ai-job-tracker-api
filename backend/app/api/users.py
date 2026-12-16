from typing import Annotated
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from app.schemas.user import UserOut
from app.core.security import decode_token


router = APIRouter(prefix="/users", tags=["users"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/my_profile", response_model=UserOut)
async def get_my_profile(token: Annotated[str, Depends(oauth2_scheme)]):
    print("Execute User Endpoint!")
    user_id = decode_token(token, "access")