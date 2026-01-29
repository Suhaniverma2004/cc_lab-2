from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from database import get_db
from fastapi.templating import Jinja2Templates\

app = FastAPI()
SRN = "PES2UG23CS614"
templates = Jinja2Templates(directory="templates")

@app.get("/events", response_class=HTMLResponse)
def events(request: Request, user: str):
    db = get_db()
    rows = db.execute("SELECT * FROM events").fetchall()

    return templates.TemplateResponse(
        "events.html",
        {"request": request, "events": rows, "user": user}
    )