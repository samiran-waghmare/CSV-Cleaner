from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="CSV Cleaner")


@app.get("/", response_class=HTMLResponse)
def index():
    return "<h1>CSV Cleaner</h1><p>Starter scaffold. Build the upload + cleaning UI here.</p>"
