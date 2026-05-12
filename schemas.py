from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class PomodoroSessions(BaseModel):
    task_id: int
    user_id: int
    session_type: str
    duration_minutes: int
    completed: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None


class ReadPomodoroSessions(BaseModel):
    task_id: int
    user_id: int
    session_type: str
    duration_minutes: int
    completed: int
    started_at_dt: Optional[Any]=None
    ended_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    estimated_pomodoros: int
    completed_pomodoros: int
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    priority: str
    status: str
    estimated_pomodoros: int
    completed_pomodoros: int
    due_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: int
    work_duration: int
    short_break: int
    long_break: int
    auto_start: int


class ReadUserSettings(BaseModel):
    user_id: int
    work_duration: int
    short_break: int
    long_break: int
    auto_start: int
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    estimated_pomodoros: Union[int, float] = Field(...)
    completed_pomodoros: Union[int, float] = Field(...)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=20)
    status: str = Field(..., max_length=20)
    estimated_pomodoros: Union[int, float] = Field(...)
    completed_pomodoros: Union[int, float] = Field(...)
    due_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPomodoroSessions(BaseModel):
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    completed: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPomodoroSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    completed: Union[int, float] = Field(...)
    started_at_dt: Optional[str]=None
    ended_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    work_duration: Union[int, float] = Field(...)
    short_break: Union[int, float] = Field(...)
    long_break: Union[int, float] = Field(...)
    auto_start: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    work_duration: Union[int, float] = Field(...)
    short_break: Union[int, float] = Field(...)
    long_break: Union[int, float] = Field(...)
    auto_start: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPomodoroSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_pomodoro_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePomodoroSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pomodoro_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
