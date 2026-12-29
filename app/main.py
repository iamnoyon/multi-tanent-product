# This is the main entry point for the FastAPI application.
from app.core.logger import logger
from pathlib import Path
from app.core.db import engine, Base
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.register_route import register_router
from fastapi.exceptions import RequestValidationError
from app.core.create_superadmin import create_super_admin
from fastapi.responses import HTMLResponse, FileResponse

BASE_DIR = Path(__file__).resolve().parent


# Create an instance of the FastAPI application
app = FastAPI(
    title="FastAPI Application",
    description="This is a FastAPI application with PostgreSQL integration.",
    version="1.0.0",
    
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    errors = []

    for error in exc.errors():
        field = str(error["loc"][-1])
        message = error["msg"]

        errors.append({
            "field": field,
            "message": message
        })

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "errors": errors
        }
    )

# Define a route for the root endpoint
@app.get("/", response_class=HTMLResponse)
def read_root():
    return FileResponse(
        BASE_DIR / "templates" / "index.html",
        media_type="text/html"
    )


# Include the registration router in the main application
app.include_router(register_router)


# Define a startup event to check the database connection
@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)  # Create tables if they don't exist
    try:
        with engine.connect():
            print("✅ PostgreSQL Connected Successfully!")

            # Create dummy supperadmin in the system
            create_super_admin(flag=True) 


    except Exception as e:
        print(f"❌ PostgreSQL Connection Failed: {e}")