from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Wallets(BaseModel):
    user_id: Optional[int]=None
    currency: Optional[str]=None
    balance: Optional[float]=None
    blocked_margin: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadWallets(BaseModel):
    user_id: Optional[int]=None
    currency: Optional[str]=None
    balance: Optional[float]=None
    blocked_margin: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    instrument_symbol: Optional[str]=None
    side: Optional[str]=None
    quantity: Optional[int]=None
    price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    instrument_symbol: Optional[str]=None
    side: Optional[str]=None
    quantity: Optional[int]=None
    price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tradeexecutions(BaseModel):
    order_id: Optional[int]=None
    executed_price: Optional[float]=None
    executed_quantity: Optional[int]=None
    commission_fee: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadTradeexecutions(BaseModel):
    order_id: Optional[int]=None
    executed_price: Optional[float]=None
    executed_quantity: Optional[int]=None
    commission_fee: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    wallet_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    wallet_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTransactions(BaseModel):
    wallet_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWallets(BaseModel):
    user_id: Optional[int]=None
    currency: Optional[str]=None
    balance: Optional[Any]=None
    blocked_margin: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[int]=None
    instrument_symbol: Optional[str]=None
    side: Optional[str]=None
    quantity: Optional[int]=None
    price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTradeexecutionsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    executed_price: Optional[Any]=None
    executed_quantity: Optional[int]=None
    commission_fee: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTradeexecutions(BaseModel):
    order_id: Optional[int]=None
    executed_price: Optional[Any]=None
    executed_quantity: Optional[int]=None
    commission_fee: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    wallet_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWalletsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    currency: Optional[str]=None
    balance: Optional[Any]=None
    blocked_margin: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    instrument_symbol: Optional[str]=None
    side: Optional[str]=None
    quantity: Optional[int]=None
    price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    email: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWalletsIdQueryParams(BaseModel):
    """Query parameter validation for get_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTradeexecutionsIdQueryParams(BaseModel):
    """Query parameter validation for get_tradeexecutions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWalletsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTradeexecutionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tradeexecutions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
