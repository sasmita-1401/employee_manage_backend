from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import date

# Employee Schemas
class EmployeeBase(BaseModel):
    model_config = ConfigDict(json_schema_extra={"example": {"employeeId": "EMP001", "fullName": "John Doe", "email": "john@example.com", "department": "HR"}})
    
    employeeId: str
    fullName: str
    email: EmailStr
    department: str

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: Optional[str] = None

# Attendance Schemas
class AttendanceBase(BaseModel):
    model_config = ConfigDict(json_schema_extra={"example": {"employeeId": "EMP001", "date": "2024-01-01", "status": "Present"}})
    
    employeeId: str
    date: date
    status: str
    fullName: Optional[str] = None
    email: Optional[EmailStr] = None
    department: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class Attendance(AttendanceBase):
    id: Optional[str] = None
