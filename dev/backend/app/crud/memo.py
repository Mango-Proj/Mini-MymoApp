from sqlalchemy.orm import Session

from app.models.memo import Memo
from app.schemas.memo import CreateMemoInput, UpdateMemoInput


def get_memos(db: Session) -> list[Memo]:
    return db.query(Memo).all()


def get_memo(db: Session, memo_id: int) -> Memo | None:
    return db.query(Memo).filter(Memo.id == memo_id).first()


def get_user_memos(db: Session, user_id: int) -> list[Memo]:
    return db.query(Memo).filter(Memo.user_id == user_id).all()


def create_memo(db: Session, user_id: int, data: CreateMemoInput) -> Memo:
    memo = Memo(
        subject=data.subject,
        content=data.content,
        type=data.memotype,
        year=data.year,
        month=data.month,
        day=data.day,
        user_id=user_id,
    )
    db.add(memo)
    db.commit()
    db.refresh(memo)
    return memo


def update_memo(db: Session, memo_id: int, data: UpdateMemoInput) -> Memo | None:
    memo = get_memo(db, memo_id)
    if not memo:
        return None
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(memo, field, value)
    db.commit()
    db.refresh(memo)
    return memo


def delete_memo(db: Session, memo_id: int) -> bool:
    memo = get_memo(db, memo_id)
    if not memo:
        return False
    db.delete(memo)
    db.commit()
    return True


def delete_user_memos(db: Session, user_id: int) -> int:
    count = db.query(Memo).filter(Memo.user_id == user_id).delete()
    db.commit()
    return count
