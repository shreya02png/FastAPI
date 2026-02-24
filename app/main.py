# Create FastAPI app
# Include routers
# Mount static folder
# Setup templates
# Add middleware (sessions)
# Create tables (Base.metadata.create_all)

# Only configuration and app setup.


from fastapi import FastAPI
from fastapi.responses import RedirectResponse,HTMLResponse
from .database import engine, Base
from . import models
from starlette.middleware.sessions import SessionMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import Request

from .routes import users


app=FastAPI()


app.add_middleware(SessionMiddleware, secret_key="supersecretkey",session_cookie="session")


templates = Jinja2Templates(directory="app/templates")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(users.router)
#create tables in database
Base.metadata.create_all(bind=engine)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(url="/login", status_code=303)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "user_id": user_id
    })