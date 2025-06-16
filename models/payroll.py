# High-quality models for a Restaurant CRM System
# Using dataclasses and SQLAlchemy ORM style

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Optional

# --- Base Model Imports for ORM mapping ---
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Date, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Payroll(Base):
    __tablename__ = 'payrolls'
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'))
    month = Column(String)
    gross_salary = Column(Float)
    deductions = Column(Float)
    net_pay = Column(Float)