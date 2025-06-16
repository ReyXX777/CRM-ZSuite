# High-quality models for a Restaurant CRM System
# Using dataclasses and SQLAlchemy ORM style

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional

# --- Base Model Imports for ORM mapping ---
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Date, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Finance(Base):
    __tablename__ = 'finance'
    id = Column(Integer, primary_key=True)
    type = Column(String)
    amount = Column(Float)
    entry_date = Column(Date)
    note = Column(String)