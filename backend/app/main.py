from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


def create_app() -> FastAPI:
    app = FastAPI(
        title="Language Agnostic Campus Chatbot",
        version="1.0.0",
        description="Multilingual, context-aware campus chatbot for Smart India Hackathon problem statement.",
    )

    # CORS (allow frontend dev origin, can be configured via env later)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    from .api import chat, admin, health, integrations
    app.include_router(health.router, prefix="/api", tags=["health"])
    app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
    app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
    app.include_router(integrations.router, prefix="/api/integrations", tags=["integrations"])

    # Mount static files (frontend)
    # Mount this AFTER API routes to ensure API routes take precedence if any overlap occurs (though they shouldn't)
    import os
    from fastapi.staticfiles import StaticFiles
    
    # Calculate path to frontend relative to this file
    # This file is in backend/app/main.py
    # Frontend is in ../../frontend
    current_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dir = os.path.join(current_dir, "..", "..", "frontend")
    
    if os.path.exists(frontend_dir):
        app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
    else:
        print(f"WARNING: Frontend directory not found at {frontend_dir}")

    return app


app = create_app()


