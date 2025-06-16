# High-quality models for a Restaurant CRM System
# Using dataclasses and SQLAlchemy ORM style

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional

# --- Base Model Imports for ORM mapping ---
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Date, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class OnlineOrder(Base):
    __tablename__ = 'online_orders'
    id = Column(Integer, primary_key=True)
    platform = Column(String)
    order_reference = Column(String)
    customer_name = Column(String)
    total_amount = Column(Float)
    delivery_address = Column(String)
    placed_at = Column(DateTime, default=datetime.utcnow)