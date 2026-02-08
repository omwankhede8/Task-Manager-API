from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_db_and_tables
from app.routes import router

# Create FastAPI app with enhanced Swagger documentation
app = FastAPI(
    title="Task Manager API",
    description="""
    ## A Simple Task Manager API with JWT Authentication
    
    ### Features:
    * **User Authentication** - Register and login with JWT tokens
    * **Task Management** - Create, read, update, and delete tasks
    * **Task Completion** - Mark tasks as completed
    * **Secure** - Protected routes with JWT authentication
    
    ### How to Use:
    1. Register a new user using `/register`
    2. Login using `/token` to get your access token
    3. Click the **Authorize** button (🔓) and enter: `Bearer YOUR_TOKEN`
    4. Now you can access all protected endpoints!
    
    ### Authentication:
    Use the token endpoint to get your JWT token, then click **Authorize** button above.
    """,
    version="1.0.0",
    contact={
        "name": "Task Manager API Support",
        "email": "support@taskmanager.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    openapi_tags=[
        {
            "name": "Auth",
            "description": "Authentication operations - Register, login, and user management"
        },
        {
            "name": "Tasks",
            "description": "Task management operations - Create, read, update, delete tasks"
        },
        {
            "name": "Root",
            "description": "Root endpoint and API information"
        }
    ]
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)


@app.on_event("startup")
def on_startup():
    """Create database tables on startup"""
    create_db_and_tables()


@app.get("/", tags=["Root"])
def read_root():
    """
    ## Root Endpoint
    
    Welcome to the Task Manager API!
    
    ### Available Documentation:
    - **Swagger UI**: [/docs](/docs)
    - **ReDoc**: [/redoc](/redoc)
    - **OpenAPI JSON**: [/openapi.json](/openapi.json)
    """
    return {
        "message": "Welcome to Task Manager API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "openapi": "/openapi.json"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
