from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.delete('/users/user_id')
async def delete_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/transactions/')
async def get_transactions(db: Session = Depends(get_db)):
    try:
        return await service.get_transactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id')
async def get_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/accounts/')
async def get_accounts(db: Session = Depends(get_db)):
    try:
        return await service.get_accounts(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/accounts/account_id')
async def get_accounts_account_id(account_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_accounts_account_id(db, account_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/accounts/')
async def post_accounts(raw_data: schemas.PostAccounts, db: Session = Depends(get_db)):
    try:
        return await service.post_accounts(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/accounts/account_id/')
async def put_accounts_account_id(raw_data: schemas.PutAccountsAccountId, db: Session = Depends(get_db)):
    try:
        return await service.put_accounts_account_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/accounts/account_id')
async def delete_accounts_account_id(account_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_accounts_account_id(db, account_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/transactions/transaction_id')
async def get_transactions_transaction_id(transaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_transactions_transaction_id(db, transaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/transactions/')
async def post_transactions(raw_data: schemas.PostTransactions, db: Session = Depends(get_db)):
    try:
        return await service.post_transactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/transactions/transaction_id/')
async def put_transactions_transaction_id(raw_data: schemas.PutTransactionsTransactionId, db: Session = Depends(get_db)):
    try:
        return await service.put_transactions_transaction_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/transactions/transaction_id')
async def delete_transactions_transaction_id(transaction_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_transactions_transaction_id(db, transaction_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

