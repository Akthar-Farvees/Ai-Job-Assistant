"""
Database adapter shim.

This file replaces the previous MongoDB/Motor implementation with a thin
adapter that uses the existing SQLite SQLAlchemy models in
`app.models.database_sqlite`. It exposes the same functions the rest of
the codebase expects (`connect_db`, `close_db`, and `get_*_collection`) so
we don't need to refactor all route files immediately.

The collection objects returned implement a minimal async-friendly API
(`insert_one`, `find_one`) that maps the small set of Mongo calls used by
the routes to SQLAlchemy operations.
"""

from typing import Optional, Dict, Any
from datetime import datetime
from app.utils.config import settings
from app.models import database_sqlite as sqlite_db

# Initialize SQLite DB on startup
async def connect_db():
    """Initialize SQLite database (create tables)."""
    # Only initialize SQLite when the configured database type is sqlite
    if settings.database_type.lower() != "sqlite":
        return
    sqlite_db.init_db()

async def close_db():
    """No-op for SQLite (connection pooling handled by SQLAlchemy)."""
    return


class _CollectionAdapter:
    """Minimal adapter to provide async-like insert_one/find_one used by routes.

    This adapter intentionally returns simple dicts shaped like previous
    Mongo documents so existing route code requires minimal changes.
    """

    def __init__(self, model):
        self.model = model

    async def insert_one(self, doc: Dict[str, Any]):
        # Map expected Mongo fields to SQLAlchemy model
        db = sqlite_db.SessionLocal()
        try:
            obj = self.model()
            # Common mappings
            if "_id" in doc:
                setattr(obj, "id", doc.get("_id"))
            if "filename" in doc:
                setattr(obj, "filename", doc.get("filename"))
            if "text" in doc:
                setattr(obj, "text_content", doc.get("text"))
            if "uploaded_at" in doc:
                setattr(obj, "created_at", doc.get("uploaded_at"))
            # Save
            db.add(obj)
            db.commit()
            return {"inserted_id": getattr(obj, "id", None)}
        finally:
            db.close()

    async def find_one(self, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        db = sqlite_db.SessionLocal()
        try:
            # Support lookup by _id
            if "_id" in query:
                rid = query.get("_id")
                row = db.query(self.model).filter(self.model.id == rid).first()
            else:
                # Fallback: try to match by id if provided as 'id'
                if "id" in query:
                    row = db.query(self.model).filter(self.model.id == query.get("id")).first()
                else:
                    row = None

            if not row:
                return None

            # Shape to Mongo-like dict used by routes
            return {
                "_id": getattr(row, "id", None),
                "filename": getattr(row, "filename", None),
                "text": getattr(row, "text_content", None),
                "uploaded_at": getattr(row, "created_at", None),
            }
        finally:
            db.close()


# Collection accessors
def get_resumes_collection():
    return _CollectionAdapter(sqlite_db.Resume)


def get_jobs_collection():
    return _CollectionAdapter(sqlite_db.Job)


def get_recommendations_collection():
    return _CollectionAdapter(sqlite_db.SkillRecommendation)
