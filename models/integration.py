# High-quality models for a Restaurant CRM System
# Using dataclasses and SQLAlchemy ORM style

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional

# --- Base Model Imports for ORM mapping ---
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Date, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Integration(Base):
    __tablename__ = 'integrations'
    id = Column(Integer, primary_key=True)
    provider = Column(String)
    api_key = Column(String)
    is_active = Column(Boolean, default=True)