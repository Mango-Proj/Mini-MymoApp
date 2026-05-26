from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.core.auth import COOKIE_NAME, create_access_token, get_current_user, get_staff_user
from app.database.database import get_db
from app.models.account import Account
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


# ── 공개 엔드포인트 (인증 불필요) ─────────────────────────────────────────────

@router.post('')
def post_account(data: CreateAccountInput, db: Session = Depends(get_db)):
    if crud.get_account_by_email(db, data.email):
        raise HTTPException(status_code=400, detail='EMAIL ALREADY EXISTS')
    account = crud.create_account(db, data)
    return {
        'message': 'create user account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.post('/login')
def login(data: LoginInput, response: Response, db: Session = Depends(get_db)):
    account = crud.login_account(db, data.email, data.password)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID EMAIL OR PASSWORD')
    token = create_access_token(account.id)
    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,  # 7일
    )
    return {
        'message': 'login successfully',
        'user_id': account.id,
        'account': AccountRead.model_validate(account)
    }


@router.post('/logout')
def logout(response: Response):
    response.delete_cookie(key=COOKIE_NAME)
    return {'message': 'logout successfully'}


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


# ── 인증 필요 엔드포인트 ──────────────────────────────────────────────────────

@router.get('/me')
def get_me(current_user: Annotated[Account, Depends(get_current_user)]):
    return {
        'message': 'get current user successfully',
        'account': AccountRead.model_validate(current_user)
    }


@router.get('')
def get_accounts(
    _: Annotated[Account, Depends(get_staff_user)],
    db: Session = Depends(get_db),
):
    accounts = crud.get_accounts(db)
    return {
        'message': 'get all accounts successfully',
        'account': [AccountRead.model_validate(a) for a in accounts]
    }


@router.get('/{user_id}')
def get_account(
    user_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    account = crud.get_account(db, user_id)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {
        'message': f'get user {user_id} account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.put('/{user_id}')
def put_account(
    user_id: int,
    data: UpdateAccountInput,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    if current_user.id != user_id and not current_user.isadmin:
        raise HTTPException(status_code=403, detail='PERMISSION DENIED')
    account = crud.update_account(db, user_id, data)
    if not account:
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {
        'message': f'put user {user_id} account successfully',
        'account': AccountRead.model_validate(account)
    }


@router.delete('/{user_id}')
def delete_account(
    user_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    if current_user.id != user_id and not current_user.isadmin:
        raise HTTPException(status_code=403, detail='PERMISSION DENIED')
    if not crud.delete_account(db, user_id):
        raise HTTPException(status_code=400, detail='INVALID USER ID')
    return {'message': f'delete user {user_id} account successfully'}
