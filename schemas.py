from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Courses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadCourses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class NumbersA(BaseModel):
    num1: Optional[int]=None
    num2: Optional[int]=None


class ReadNumbersA(BaseModel):
    num1: Optional[int]=None
    num2: Optional[int]=None
    class Config:
        from_attributes = True


class NumbersB(BaseModel):
    num3: Optional[int]=None
    num4: Optional[int]=None


class ReadNumbersB(BaseModel):
    num3: Optional[int]=None
    num4: Optional[int]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None


class ReadStudents(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[int]=None
    course_id: Optional[int]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostCatch(BaseModel):
    keys: str = Field(..., max_length=100)
    keys1: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

