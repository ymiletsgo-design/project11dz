from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="Klub budushchego")
templates = Jinja2Templates(directory="templates")

events = [
    {
        "id": 1,
        "title": "Laboratoriya marsohodov",
        "direction": "Inzheneriya",
        "seats": 8,
        "status": "Открыта",
    },
    {
        "id": 2,
        "title": "Kosmicheskii kvest",
        "direction": "Igry",
        "seats": 0,
        "status": "Регистрация завершена",
    },
    {
        "id": 3,
        "title": "Sborka robota iz palok",
        "direction": "Robototekhnika",
        "seats": 5,
        "status": "Открыта",
    },
]


class Event(BaseModel):
    id: int
    title: str
    direction: str
    seats: int
    status: str


@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"events": events},
    )


@app.get("/api/events", response_model=list[Event])
def get_events():
    return events


@app.get("/api/events/open", response_model=list[Event])
def get_open_events():
    return [event for event in events if event["status"] == "Открыта"]


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
