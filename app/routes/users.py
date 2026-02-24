# Only user endpoints:
# /register (GET + POST)
# /login (GET + POST)
# /logout
# This file:
# Imports schemas
# Imports auth functions
# Uses DB session
# Renders templates

# It only calls those from other files.


from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..auth import verify_password

from ..database import get_db
from ..models import User
from ..auth import hash_password, verify_password

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")


# ================= REGISTER =================

@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})


@router.post("/register", response_class=HTMLResponse)
def register_user(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    print("Register function is running")
    existing_user = db.query(User).filter(User.username == username).first()

    if existing_user:
        return templates.TemplateResponse("register.html", {
            "request": request,
            "message": "Username already exists"
        })

    if len(password) > 72:
        return templates.TemplateResponse("register.html", {
            "request": request,
            "message": "Password too long (max 72 characters)"
        })

    hashed_pw = hash_password(password)

    new_user = User(
        username=username,
        hashed_password=hashed_pw
    )

    db.add(new_user)
    db.commit()

    return RedirectResponse(url="/login", status_code=303)


# ================= LOGIN =================

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@router.post("/login", response_class=HTMLResponse)
def login_user(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    print("Login route hit")
    user = db.query(User).filter(User.username == username).first()

    if not user:
        return templates.TemplateResponse("login.html", {
            "request": request,
            "message": "User not found"
        })

    if not verify_password(password, user.hashed_password):
        return templates.TemplateResponse("login.html", {
            "request": request,
            "message": "Incorrect password"
        })

    request.session["user_id"] = user.id
    return RedirectResponse(url="/", status_code=303)


@router.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=303)