from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class PomodoroSessions(Base):
    __tablename__ = "pomodoro_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    task_id = Column(Integer)
    user_id = Column(Integer)
    session_type = Column(String)
    duration_minutes = Column(Integer)
    completed = Column(Integer)
    started_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    ended_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Tasks(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    title = Column(String)
    description = Column(String, nullable=True)
    priority = Column(String)
    status = Column(String)
    estimated_pomodoros = Column(Integer)
    completed_pomodoros = Column(Integer)
    due_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserSettings(Base):
    __tablename__ = "user_settings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    work_duration = Column(Integer)
    short_break = Column(Integer)
    long_break = Column(Integer)
    auto_start = Column(Integer)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


