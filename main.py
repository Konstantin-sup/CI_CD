from fastapi import FastAPI
from fastapi.responses import JSONResponse


app = FastAPI()

@app.get("/health")
def send_condition():
    return JSONResponse(status_code=200, content={"message": "API is healthy"})


