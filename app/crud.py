import uuid
from typing import Any

from sqlmodel import Session, select

from app.models import Item, ItemCreate, User, UserCreate, UserUpdate
