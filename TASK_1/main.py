from fastapi import FastAPI,Request
from routes import index
from config.db import engine
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    messages = []
    for err in exc.errors():
        loc = err['loc'][-1]
        if err['type'] == 'value_error.missing':
            messages.append(f"{loc.capitalize()} is required")
        else:
            messages.append(err['msg'])
    return JSONResponse(status_code=400, content={"message": messages})


app.include_router(index.router)

@app.get("/test")
def test():
    return {"msg": "FastAPI server running"}

@app.on_event("startup")
def startup():
    try:
        with engine.connect() as conn:
            print("PostgreSQL connection successful!")
    except Exception as e:
        print("Error connecting to PostgreSQL:", e)
