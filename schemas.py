from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DutyEntries(BaseModel):
    serial_number: int
    user_id: int
    duty_type_id: int
    entry_date: str
    time_from: str
    time_to: str
    duration_minutes: int
    note: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDutyEntries(BaseModel):
    serial_number: int
    user_id: int
    duty_type_id: int
    entry_date: str
    time_from: str
    time_to: str
    duration_minutes: int
    note: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DutyTypes(BaseModel):
    name: str
    color_code: str
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadDutyTypes(BaseModel):
    name: str
    color_code: str
    is_active: int
    created_at_dt: Optional[Any]=None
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



class PostDutyTypes(BaseModel):
    name: str = Field(..., max_length=100)
    color_code: str = Field(..., max_length=10)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDutyTypesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    color_code: str = Field(..., max_length=10)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDutyEntries(BaseModel):
    serial_number: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    duty_type_id: Union[int, float] = Field(...)
    entry_date: str = Field(..., max_length=100)
    time_from: str = Field(..., max_length=10)
    time_to: str = Field(..., max_length=10)
    duration_minutes: Union[int, float] = Field(...)
    note: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDutyEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    serial_number: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    duty_type_id: Union[int, float] = Field(...)
    entry_date: str = Field(..., max_length=100)
    time_from: str = Field(..., max_length=10)
    time_to: str = Field(..., max_length=10)
    duration_minutes: Union[int, float] = Field(...)
    note: Optional[str]=None
    created_at_dt: Optional[str]=None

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



# Query Parameter Validation Schemas

class GetDutyTypesIdQueryParams(BaseModel):
    """Query parameter validation for get_duty_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDutyEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_duty_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDutyEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_duty_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class DeleteDutyTypesIdQueryParams(BaseModel):
    """Query parameter validation for delete_duty_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
