from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_wallets(db: Session):

    query = db.query(models.Wallets)

    wallets_all = query.all()
    wallets_all = (
        [new_data.to_dict() for new_data in wallets_all] if wallets_all else wallets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_all": wallets_all},
    }
    return res


async def get_tradeexecutions(db: Session):

    query = db.query(models.Tradeexecutions)

    tradeexecutions_all = query.all()
    tradeexecutions_all = (
        [new_data.to_dict() for new_data in tradeexecutions_all]
        if tradeexecutions_all
        else tradeexecutions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tradeexecutions_all": tradeexecutions_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_wallets_id(db: Session, id: int):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    wallets_one = query.first()

    wallets_one = (
        (
            wallets_one.to_dict()
            if hasattr(wallets_one, "to_dict")
            else vars(wallets_one)
        )
        if wallets_one
        else wallets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_one": wallets_one},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_tradeexecutions_id(db: Session, id: int):

    query = db.query(models.Tradeexecutions)
    query = query.filter(and_(models.Tradeexecutions.id == id))

    tradeexecutions_one = query.first()

    tradeexecutions_one = (
        (
            tradeexecutions_one.to_dict()
            if hasattr(tradeexecutions_one, "to_dict")
            else vars(tradeexecutions_one)
        )
        if tradeexecutions_one
        else tradeexecutions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tradeexecutions_one": tradeexecutions_one},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    wallet_id: int = raw_data.wallet_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "status": status,
        "wallet_id": wallet_id,
        "created_at_dt": created_at_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def post_wallets(db: Session, raw_data: schemas.PostWallets):
    user_id: int = raw_data.user_id
    currency: str = raw_data.currency
    balance: float = raw_data.balance
    blocked_margin: float = raw_data.blocked_margin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "balance": balance,
        "user_id": user_id,
        "currency": currency,
        "created_at_dt": created_at_dt,
        "blocked_margin": blocked_margin,
    }
    new_wallets = models.Wallets(**record_to_be_added)
    db.add(new_wallets)
    db.commit()
    # db.refresh(new_wallets)
    wallets_inserted_record = new_wallets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_inserted_record": wallets_inserted_record},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    user_id: int = raw_data.user_id
    instrument_symbol: str = raw_data.instrument_symbol
    side: str = raw_data.side
    quantity: int = raw_data.quantity
    price: float = raw_data.price
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "side": side,
        "price": price,
        "status": status,
        "user_id": user_id,
        "quantity": quantity,
        "created_at_dt": created_at_dt,
        "instrument_symbol": instrument_symbol,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    # db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_tradeexecutions_id(db: Session, raw_data: schemas.PutTradeexecutionsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    executed_price: float = raw_data.executed_price
    executed_quantity: int = raw_data.executed_quantity
    commission_fee: float = raw_data.commission_fee
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tradeexecutions)
    query = query.filter(and_(models.Tradeexecutions.id == id))
    tradeexecutions_edited_record = query.first()

    if tradeexecutions_edited_record:
        for key, value in {
            "id": id,
            "order_id": order_id,
            "created_at_dt": created_at_dt,
            "commission_fee": commission_fee,
            "executed_price": executed_price,
            "executed_quantity": executed_quantity,
        }.items():
            setattr(tradeexecutions_edited_record, key, value)

        db.commit()

        # db.refresh(tradeexecutions_edited_record)

        tradeexecutions_edited_record = (
            tradeexecutions_edited_record.to_dict()
            if hasattr(tradeexecutions_edited_record, "to_dict")
            else vars(tradeexecutions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tradeexecutions_edited_record": tradeexecutions_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    email: str = raw_data.email
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "kyc_status": kyc_status,
        "created_at_dt": created_at_dt,
        "hashed_password": hashed_password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_tradeexecutions(db: Session, raw_data: schemas.PostTradeexecutions):
    order_id: int = raw_data.order_id
    executed_price: float = raw_data.executed_price
    executed_quantity: int = raw_data.executed_quantity
    commission_fee: float = raw_data.commission_fee
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "order_id": order_id,
        "created_at_dt": created_at_dt,
        "commission_fee": commission_fee,
        "executed_price": executed_price,
        "executed_quantity": executed_quantity,
    }
    new_tradeexecutions = models.Tradeexecutions(**record_to_be_added)
    db.add(new_tradeexecutions)
    db.commit()
    # db.refresh(new_tradeexecutions)
    tradeexecutions_inserted_record = new_tradeexecutions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tradeexecutions_inserted_record": tradeexecutions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    wallet_id: int = raw_data.wallet_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "status": status,
            "wallet_id": wallet_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def put_wallets_id(db: Session, raw_data: schemas.PutWalletsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    currency: str = raw_data.currency
    balance: float = raw_data.balance
    blocked_margin: float = raw_data.blocked_margin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))
    wallets_edited_record = query.first()

    if wallets_edited_record:
        for key, value in {
            "id": id,
            "balance": balance,
            "user_id": user_id,
            "currency": currency,
            "created_at_dt": created_at_dt,
            "blocked_margin": blocked_margin,
        }.items():
            setattr(wallets_edited_record, key, value)

        db.commit()

        # db.refresh(wallets_edited_record)

        wallets_edited_record = (
            wallets_edited_record.to_dict()
            if hasattr(wallets_edited_record, "to_dict")
            else vars(wallets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_edited_record": wallets_edited_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    instrument_symbol: str = raw_data.instrument_symbol
    side: str = raw_data.side
    quantity: int = raw_data.quantity
    price: float = raw_data.price
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "side": side,
            "price": price,
            "status": status,
            "user_id": user_id,
            "quantity": quantity,
            "created_at_dt": created_at_dt,
            "instrument_symbol": instrument_symbol,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        # db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    email: str = raw_data.email
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "kyc_status": kyc_status,
            "created_at_dt": created_at_dt,
            "hashed_password": hashed_password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def delete_wallets_id(db: Session, id: int):

    query = db.query(models.Wallets)
    query = query.filter(and_(models.Wallets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wallets_deleted = record_to_delete.to_dict()
    else:
        wallets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wallets_deleted": wallets_deleted},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_tradeexecutions_id(db: Session, id: int):

    query = db.query(models.Tradeexecutions)
    query = query.filter(and_(models.Tradeexecutions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tradeexecutions_deleted = record_to_delete.to_dict()
    else:
        tradeexecutions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tradeexecutions_deleted": tradeexecutions_deleted},
    }
    return res
