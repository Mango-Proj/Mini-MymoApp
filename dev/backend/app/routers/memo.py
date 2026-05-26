from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import get_current_user, get_staff_user
from app.database.database import get_db
from app.models.account import Account
from app.schemas.memo import CreateMemoInput, MemoRead, UpdateMemoInput
from app.crud import memo as crud

router = APIRouter(prefix='/memo', tags=['memo'])


@router.get('')
def get_memos(
    _: Annotated[Account, Depends(get_staff_user)],
    db: Session = Depends(get_db),
):
    memos = crud.get_memos(db)
    return {
        'message': 'get all memos successfully',
        'data': [MemoRead.model_validate(m) for m in memos]
    }


@router.get('/user/{user_id}')
def get_user_memos(
    user_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    memos = crud.get_user_memos(db, user_id)
    user_memo = [
        {
            'id': memo.id,
            'subject': memo.subject,
            'type': memo.type,
            'date': f"{memo.year:04}/{memo.month:02}/{memo.day:02}"
        }
        for memo in memos
    ]
    return {
        'message': 'get user memo successfully',
        'data': user_memo
    }


@router.post('/user/{user_id}')
def create_memo(
    user_id: int,
    data: CreateMemoInput,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    memo = crud.create_memo(db, user_id, data)
    return {
        'message': f'create user {user_id} memo successfully',
        'data': MemoRead.model_validate(memo)
    }


@router.delete('/user/{user_id}')
def delete_user_memos(
    user_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    crud.delete_user_memos(db, user_id)
    return {'message': f'delete user {user_id} all memos successfully'}


@router.get('/{memo_id}')
def get_memo(
    memo_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    memo = crud.get_memo(db, memo_id)
    if not memo:
        raise HTTPException(status_code=400, detail='INVALID MEMO ID')
    return MemoRead.model_validate(memo)


@router.put('/{memo_id}')
def put_memo(
    memo_id: int,
    data: UpdateMemoInput,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    memo = crud.update_memo(db, memo_id, data)
    if not memo:
        raise HTTPException(status_code=400, detail='INVALID MEMO ID')
    return {
        'message': f'put memo {memo_id} successfully',
        'data': MemoRead.model_validate(memo)
    }


@router.delete('/{memo_id}')
def delete_memo(
    memo_id: int,
    current_user: Annotated[Account, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    if not crud.delete_memo(db, memo_id):
        raise HTTPException(status_code=400, detail='INVALID MEMO ID')
    return {'message': f'delete memo {memo_id} successfully'}
