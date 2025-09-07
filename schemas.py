from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    user_id: Optional[int]=None
    balance: Optional[float]=None


class ReadAccounts(BaseModel):
    user_id: Optional[int]=None
    balance: Optional[float]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    account_id: Optional[int]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadTransactions(BaseModel):
    account_id: Optional[int]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    user_id: Optional[int]=None
    balance: Optional[str]=None

    class Config:
        from_attributes = True



class PutAccountsAccountId(BaseModel):
    account_id: Optional[int]=None
    user_id: Optional[int]=None
    balance: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    account_id: Optional[int]=None
    amount: Optional[str]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsTransactionId(BaseModel):
    transaction_id: Optional[int]=None
    account_id: Optional[int]=None
    amount: Optional[str]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True

