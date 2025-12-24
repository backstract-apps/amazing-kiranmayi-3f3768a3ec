from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Courses(Base):
    __tablename__ = 'courses'
    course_id = Column(Integer, primary_key=True, autoincrement=True )
    course_name = Column(String, primary_key=False, autoincrement=True )
    description = Column(Text, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class NumbersA(Base):
    __tablename__ = 'numbers_a'
    id = Column(Integer, primary_key=True, autoincrement=True )
    num1 = Column(Integer, primary_key=False )
    num2 = Column(Integer, primary_key=False )


class NumbersB(Base):
    __tablename__ = 'numbers_b'
    id = Column(Integer, primary_key=True, autoincrement=True )
    num3 = Column(Integer, primary_key=False )
    num4 = Column(Integer, primary_key=False )


class Students(Base):
    __tablename__ = 'students'
    student_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    age = Column(Integer, primary_key=False )
    course_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


