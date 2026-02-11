"""Main FastAPI application"""
from fastapi import FastAPI
from app.routes import router as tasks_router


# Create FastAPI app
app = FastAPI(
    title="Task Management API",
    description="A RESTful API for managing tasks with CRUD operations and filtering capabilities",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include routers
app.include_router(tasks_router)


@app.get("/", tags=["health"])
def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "Task Management API is running",
        "version": "1.0.0"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
