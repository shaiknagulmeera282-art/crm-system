
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db


def create_app() -> FastAPI:
    app = FastAPI(
        title="CRM Management System",
        description="A production-oriented Customer Relationship Management API",
        version="1.0.0",
    )

    @app.get("/", tags=["Health"])
    async def root():
        return {
            "message": "Welcome to CRM Management System",
            "status": "running",
        }

    @app.get("/health", tags=["Health"])
    async def health():
        return {"status": "healthy"}

    @app.get("/health/database", tags=["Health"])
    async def database_health(db: Session = Depends(get_db)):
        try:
            db.execute(text("SELECT 1"))
            return {
                "status": "healthy",
                "database": "connected",
            }
        except Exception:
            raise HTTPException(
                status_code=503,
                detail={
                    "status": "unhealthy",
                    "database": "disconnected",
                },
            )

    return app


app = create_app()
