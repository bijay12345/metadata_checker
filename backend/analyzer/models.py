from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional
from decimal import Decimal


class Severity(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class AnalysisReportResponse(BaseModel):
    file_name: Optional[str] = None
    file_size: Optional[str] = None
    file_type: Optional[str] = None
    pdf_version: Optional[str] = None
    created_date: Optional[datetime] = None
    modified_date: Optional[datetime] = None
    author: Optional[str] = None
    creator: Optional[str] = None
    producer: Optional[str] = None
    title: Optional[str] = None
    subject: Optional[str] = None
    keywords: Optional[str] = None
    page_count: Optional[str] = None
    encryption_status: Optional[str] = None


class Finding(BaseModel):
    title: str
    severity: Severity
    confidence: float
    explanation: str
