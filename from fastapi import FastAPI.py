from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

class CalcRequest(BaseModel):
    expression: str

@app.get("/")
def root():
    return FileResponse("static/index.html")

@app.post("/api/calc")
def calculate(req: CalcRequest):
    try:
        result = eval(req.expression, {"__builtins__": {}})
        return {"result": result, "expression": req.expression}
    except Exception as e:
        return {"error": str(e), "expression": req.expression}

app.mount("/static", StaticFiles(directory="static"), name="static")