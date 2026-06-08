from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: str
    name: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    class Config:
        from_attributes = True

# Destination Schemas
class DestinationBase(BaseModel):
    name: str
    location: str

class DestinationCreate(DestinationBase):
    pass

class DestinationResponse(DestinationBase):
    id: int
    class Config:
        from_attributes = True

# Tour Schemas
class TourBase(BaseModel):
    title: str
    price: float
    destination_id: int

class TourCreate(TourBase):
    pass

class TourResponse(TourBase):
    id: int
    class Config:
        from_attributes = True

# Booking Schemas
class BookingBase(BaseModel):
    user_id: int
    tour_id: int

class BookingCreate(BookingBase):
    pass

class BookingResponse(BookingBase):
    id: int
    booking_date: datetime
    class Config:
        from_attributes = True
