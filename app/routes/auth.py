from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.database.models import User
from app.utils.auth import verify_password, create_access_token, get_password_hash, decode_token
from fastapi.templating import Jinja2Templates
import os

router = APIRouter()

template_dir = os.path.join(os.path.dirname(__file__), '../templates')
templates = Jinja2Templates(directory=template_dir)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Render login page."""
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login endpoint - authenticate user and return token."""
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/register")
async def register(username: str, password: str, db: Session = Depends(get_db)):
    """Register a new user."""
    # Check if user exists
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Create new user
    hashed_password = get_password_hash(password)
    user = User(username=username, hashed_password=hashed_password, role="user")
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return {"status": "User created successfully", "user_id": user.id}

@router.get("/users/me")
async def read_users_me(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current user information."""
    username = decode_token(token)
    if not username:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user.id,
        "username": user.username,
        "role": user.role
    }

@router.get("/logout")
async def logout_get(request: Request):
    """Logout user by clearing token via GET redirect."""
    response = RedirectResponse(url="/login")
    response.delete_cookie("access_token")
    return response

@router.post("/logout")
async def logout(request: Request):
    """Logout user by clearing token via POST redirect."""
    response = RedirectResponse(url="/login")
    response.delete_cookie("access_token")
    return response