# High-quality models for a Restaurant CRM System
# Using dataclasses and SQLAlchemy ORM style

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional

# --- Base Model Imports for ORM mapping ---
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Date, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Billing(Base):
    __tablename__ = 'billing'
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    payment_method = Column(String)
    paid = Column(Boolean, default=False)
    paid_at = Column(DateTime)
    invoice_number = Column(String)
    order = relationship("Order")