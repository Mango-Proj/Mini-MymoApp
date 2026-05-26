from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.account import (
    AccountRead,
    CreateAccountInput,
    FindEmailInput,
    LoginInput,
    ResetPasswordVerifyInput,
    UpdateAccountInput,
)
from app.crud import account as crud

router = APIRouter(prefix='/account', tags=['account'])


@router.get('')
def get_accounts(db: Session = Depends(get_db)):
    accounts = crud.get_accounts(db)
    return {
        'message': 'get all accounts successfully',
        'account': [AccountRead.model_validate(a) for a in accounts]
    }


@router.post('')
def post_account(data: CreateAccountInput, db: Session = Depends(get_db)):
    if crud.get_account_by_email(db, data.email):
        raise HTTPException(status_code=400, detail='EMAIL ALREADY EXISTS')
    account = crud.create_account(db, data)
    return {
        'message': 'create user account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.get('/{user_id}')
def get_account(user_id: int, db: Session = Depends(get_db)):
    account = crud.get_account(db, user_id)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {
        'message': f'get user {user_id} account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.put('/{user_id}')
def put_account(user_id: int, data: UpdateAccountInput, db: Session = Depends(get_db)):
    account = crud.update_account(db, user_id, data)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {
        'message': f'put user {user_id} account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.delete('/{user_id}')
def delete_account(user_id: int, db: Session = Depends(get_db)):
    if not crud.delete_account(db, user_id):
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {'message': f'delete user {user_id} account successfully'}


@router.post('/find-email')
def find_email(data: FindEmailInput, db: Session = Depends(get_db)):
    account = crud.get_account_by_name_phone(db, data.name, data.phone)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID REQUEST: name and phone')
    return account.email


@router.post('/reset-password-verify')
def reset_password_verify(data: ResetPasswordVerifyInput, db: Session = Depends(get_db)):
    account = crud.get_account_by_name_email(db, data.name, data.email)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID REQUEST: name and email')
    return {
        'message': 'reset password verify successfully',
        'user_id': account.id
    }


@router.post('/reset-password-complete')
def reset_password_complete(user_id: int, newpassword: str, db: Session = Depends(get_db)):
    account = crud.update_account_password(db, user_id, newpassword)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {'message': 'reset password successfully'}


@router.post('/login')
def login(data: LoginInput, db: Session = Depends(get_db)):
    account = crud.login_account(db, data.email, data.password)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID EMAIL OR PASSWORD')
    return {
        'message': 'login successfully',
        'user_id': account.id,
        'account': AccountRead.model_validate(account)
    }


@router.post('/logout')
def logout():
    return {'message': 'logout successfully'}
