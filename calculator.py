from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="Calculator API")

#Mount Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")


class CalcRequest(BaseModel):
    expression: str


class CalcResponse(BaseModel):
    result: float | str   
    expression: str
    success: bool
    error: str | None = None


@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.post("/api/calc")
async def calculate(req: CalcRequest):
    try:
        result = eval(req.expression, {"__builtins__": {}})
        return CalcResponse(result=result, expression=req.expression, success=True)
    except Exception as e:
        return CalcResponse(result="Error", expression=req.expression, success=False, error=str(e))

app.mount("/static", StaticFiles(directory="static"), name="static")