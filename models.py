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




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    hashed_password = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    kyc_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Wallets(Base):
    __tablename__ = 'wallets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    currency = Column(String, primary_key=False )
    balance = Column(Float, primary_key=False )
    blocked_margin = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    instrument_symbol = Column(String, primary_key=False )
    side = Column(String, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    price = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Tradeexecutions(Base):
    __tablename__ = 'tradeexecutions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    order_id = Column(Integer, primary_key=False )
    executed_price = Column(Float, primary_key=False )
    executed_quantity = Column(Integer, primary_key=False )
    commission_fee = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    wallet_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


