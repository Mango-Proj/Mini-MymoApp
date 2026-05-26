from sqlalchemy.orm import Session
import time

from app.models.account import Account
from app.schemas.account import CreateAccountInput, UpdateAccountInput


def get_accounts(db: Session) -> list[Account]:
    return db.query(Account).all()


def get_account(db: Session, user_id: int) -> Account | None:
    return db.query(Account).filter(Account.id == user_id).first()


def get_account_by_email(db: Session, email: str) -> Account | None:
    return db.query(Account).filter(Account.email == email).first()


def get_account_by_name_phone(db: Session, name: str, phone: str) -> Account | None:
    return db.query(Account).filter(Account.name == name, Account.phone == phone).first()


def get_account_by_name_email(db: Session, name: str, email: str) -> Account | None:
    return db.query(Account).filter(Account.name == name, Account.email == email).first()


def login_account(db: Session, email: str, password: str) -> Account | None:
    return db.query(Account).filter(Account.email == email, Account.password == password).first()


def create_account(db: Session, data: CreateAccountInput) -> Account:
    account = Account(
        name=data.name,
        email=data.email,
        password=data.password,
        phone=data.phone,
        gender=data.gender,
        isstaff=False,
        isadmin=False,
        created=int(time.time()),
        modified=0,
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def update_account(db: Session, user_id: int, data: UpdateAccountInput) -> Account | None:
    account = get_account(db, user_id)
    if not account:
        return None
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(account, field, value)
    account.modified = int(time.time())
    db.commit()
    db.refresh(account)
    return account


def update_account_password(db: Session, user_id: int, new_password: str) -> Account | None:
    account = get_account(db, user_id)
    if not account:
        return None
    account.password = new_password
    account.modified = int(time.time())
    db.commit()
    db.refresh(account)
    return account


def delete_account(db: Session, user_id: int) -> bool:
    account = get_account(db, user_id)
    if not account:
        return False
    db.delete(account)
    db.commit()
    return True
