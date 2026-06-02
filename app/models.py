from sqlalchemy import (
    create_engine, Column, Integer, String, Text,
    Boolean, DateTime, ForeignKey, func
)
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from sqlalchemy.pool import NullPool
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://medsel:medsel_secret_2024@localhost:5432/medsel")

engine = create_engine(DATABASE_URL, poolclass=NullPool)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ─── MODELS ───────────────────────────────────────────

class User(Base):
    __tablename__ = "users"

    id         = Column(Integer, primary_key=True, index=True)
    username   = Column(String(80), unique=True, nullable=False, index=True)
    name       = Column(String(150), nullable=False)
    password   = Column(String(255), nullable=False)
    role       = Column(String(20), default="viewer")   # admin | editor | viewer
    active     = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Section(Base):
    __tablename__ = "sections"

    id         = Column(Integer, primary_key=True, index=True)
    slug       = Column(String(100), unique=True, nullable=False, index=True)
    name       = Column(String(150), nullable=False)
    icon       = Column(String(10), default="📁")
    order      = Column(Integer, default=99)
    active     = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    items = relationship("Item", back_populates="section", cascade="all, delete-orphan", order_by="Item.order")


class Item(Base):
    __tablename__ = "items"

    id          = Column(Integer, primary_key=True, index=True)
    section_id  = Column(Integer, ForeignKey("sections.id", ondelete="CASCADE"), nullable=False)
    title       = Column(String(200), nullable=False)
    slug        = Column(String(200), nullable=False, index=True)
    kind        = Column(String(20), default="link")    # link | iframe | text | image
    url         = Column(Text, default="")
    description = Column(Text, default="")
    content     = Column(Text, default="")              # for text / rich content
    image_path  = Column(String(500), default="")
    order       = Column(Integer, default=99)
    active      = Column(Boolean, default=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())
    updated_at  = Column(DateTime(timezone=True), onupdate=func.now())

    section = relationship("Section", back_populates="items")
