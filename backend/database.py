from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime

Base = declarative_base()

class Regulation(Base):
    __tablename__ = "regulations"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    source = Column(String(100))
    circular_number = Column(String(100))
    content = Column(Text)
    date_issued = Column(DateTime, default=datetime.now)
    status = Column(String(50), default="pending")
    summary = Column(Text, nullable=True)
    priority = Column(String(20), nullable=True)
    maps = relationship("MAP", back_populates="regulation", cascade="all, delete-orphan")

class MAP(Base):
    __tablename__ = "maps"
    id = Column(Integer, primary_key=True, index=True)
    regulation_id = Column(Integer, ForeignKey("regulations.id"))
    title = Column(String(500))
    description = Column(Text)
    department = Column(String(100))
    deadline = Column(DateTime, nullable=True)
    status = Column(String(50), default="pending")
    priority = Column(String(20), default="medium")
    measurable_outcome = Column(Text, nullable=True)
    estimated_effort_days = Column(Integer, default=30)
    completion_evidence = Column(Text, nullable=True)
    validated = Column(Boolean, default=False)
    validation_confidence = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    completed_at = Column(DateTime, nullable=True)
    regulation = relationship("Regulation", back_populates="maps")

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True, index=True)
    agent = Column(String(100))
    action = Column(String(500))
    entity_type = Column(String(50))
    entity_id = Column(Integer, nullable=True)
    timestamp = Column(DateTime, default=datetime.now)
    details = Column(Text, nullable=True)

DATABASE_URL = "sqlite:///./regwise.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    Base.metadata.create_all(bind=engine)
