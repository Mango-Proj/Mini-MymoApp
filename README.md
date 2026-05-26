# MYMO

개인 메모를 작성하고 관리하는 웹 애플리케이션.  
이벤트 · 할일 · 일기 세 가지 유형의 메모를 목록 · 월별 · 주별 캘린더로 관리할 수 있다.

---

## 기술 스택

| 영역 | 기술 |
|------|------|
| Backend | Python 3.12 · FastAPI · Uvicorn · SQLAlchemy 2 · Pydantic v2 |
| Frontend | React 18 · React Router v6 · Vite 5 |
| DB | SQLite (`mymo.db`) — `.env`의 `DATABASE_URL`로 교체 가능 |
| 인증 | JWT (HS256) · python-jose · passlib[bcrypt] |

---

## 프로젝트 구조

```
mymo/
├── README.md
├── .gitignore
├── docs/                          # 설계 문서
│   ├── requirements.md            # 요구사항 명세서
│   ├── design.md                  # 시스템 설계서
│   ├── features.md                # 기능 명세서
│   └── api.md                     # API 문서
├── test/
│   └── seed_test_data.py          # 테스트 데이터 생성 스크립트
└── dev/
    ├── backend/                   # FastAPI 백엔드
    │   ├── main.py                # 앱 진입점, CORS 설정, DB 테이블 초기화
    │   ├── requirements.txt
    │   ├── .env                   # DATABASE_URL 설정
    │   └── app/
    │       ├── database/
    │       │   └── database.py    # SQLAlchemy 엔진, 세션, Base, get_db
    │       ├── models/            # SQLAlchemy ORM 모델
    │       │   ├── account.py     # Account (accounts 테이블)
    │       │   └── memo.py        # Memo (memos 테이블)
    │       ├── schemas/           # Pydantic 스키마
    │       │   ├── account.py     # 계정 Input / Read 스키마
    │       │   └── memo.py        # 메모 Input / Read 스키마
    │       ├── core/
    │       │   └── auth.py        # JWT 생성·검증, 인증 의존성
    │       ├── crud/              # DB CRUD 함수
    │       │   ├── account.py
    │       │   └── memo.py
    │       └── routers/           # API 엔드포인트
    │           ├── account.py     # /account 라우터
    │           └── memo.py        # /memo 라우터
    │
    └── frontend/                  # React 프론트엔드
        ├── index.html
        ├── vite.config.js
        ├── package.json
        └── src/
            ├── main.jsx           # React 진입점
            ├── App.jsx            # 라우팅 설정
            ├── auth.js            # localStorage 세션 관리
            ├── api.js             # 백엔드 API 호출 함수
            ├── index.css          # 디자인 시스템 (CSS 변수)
            └── pages/
                ├── LoginPage.jsx
                ├── SignupPage.jsx
                ├── FindAccountPage.jsx
                ├── HomePage.jsx
                ├── MyPage.jsx
                ├── DeleteAccountPage.jsx
                └── AdminPage.jsx
```

---

## 실행 방법

### 백엔드

```bash
cd dev/backend
pip install -r requirements.txt
uvicorn main:app --reload
```

- API: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- 첫 실행 시 `mymo.db` 파일이 자동 생성됨

### 프론트엔드

```bash
cd dev/frontend
npm install
npm run dev
```

- 앱: `http://localhost:3000`

> 백엔드와 프론트엔드를 **동시에** 실행해야 정상 동작한다.

### DB 변경 (선택)

`dev/backend/.env`의 `DATABASE_URL`을 수정하면 다른 DB로 전환할 수 있다.

```env
# SQLite (기본값)
DATABASE_URL=sqlite:///./mymo.db

# PostgreSQL 예시
DATABASE_URL=postgresql://user:password@localhost/mymo
```

---

## 주요 기능

### 계정

| 기능 | 설명 |
|------|------|
| 회원가입 | 이름 · 이메일 · 비밀번호 · 전화번호 · 성별 등록 |
| 로그인 | 이메일 + 비밀번호 서버 검증, JWT 쿠키 발급 + localStorage 세션 저장 |
| 이메일 찾기 | 이름 + 전화번호로 가입 이메일 조회 |
| 비밀번호 재설정 | 이름 + 이메일 본인 확인 후 새 비밀번호 설정 |
| 내 정보 수정 | 전화번호 · 성별 수정 |
| 비밀번호 변경 | 로그인 상태에서 새 비밀번호로 변경 |
| 계정 삭제 | 동의 체크 후 계정 및 전체 메모 영구 삭제 |

### 메모

| 기능 | 설명 |
|------|------|
| 메모 목록 | 목록(테이블) · 월별 캘린더 · 주별 캘린더 3가지 뷰 |
| 메모 상세 | 제목 · 유형 · 날짜 · 내용 팝업 모달 표시 |
| 메모 작성 | 유형 · 날짜 · 제목 · 내용 입력 후 저장 |
| 유형별 색상 | 이벤트(보라) · 할일(초록) · 일기(노랑) |

### 관리자

| 기능 | 접근 권한 |
|------|-----------|
| 전체 메모 조회 | `isstaff` 또는 `isadmin` |
| 전체 계정 조회 | `isadmin` 전용 |

---

## API 엔드포인트

### 계정 `/account`

| 메서드 | 경로 | 설명 |
|--------|------|------|
| `GET` | `/account` | 전체 계정 목록 조회 |
| `POST` | `/account` | 계정 생성 (회원가입) |
| `GET` | `/account/{user_id}` | 계정 단건 조회 |
| `PUT` | `/account/{user_id}` | 계정 정보 수정 |
| `DELETE` | `/account/{user_id}` | 계정 삭제 |
| `POST` | `/account/login` | 로그인 |
| `POST` | `/account/logout` | 로그아웃 |
| `POST` | `/account/find-email` | 이름 + 전화번호로 이메일 찾기 |
| `POST` | `/account/reset-password-verify` | 이름 + 이메일 본인 확인 |
| `POST` | `/account/reset-password-complete` | 새 비밀번호 저장 |

### 메모 `/memo`

| 메서드 | 경로 | 설명 |
|--------|------|------|
| `GET` | `/memo` | 전체 메모 목록 조회 |
| `GET` | `/memo/{memo_id}` | 메모 단건 조회 |
| `PUT` | `/memo/{memo_id}` | 메모 수정 |
| `DELETE` | `/memo/{memo_id}` | 메모 삭제 |
| `GET` | `/memo/user/{user_id}` | 사용자별 메모 목록 조회 |
| `POST` | `/memo/user/{user_id}` | 메모 생성 |
| `DELETE` | `/memo/user/{user_id}` | 사용자 메모 전체 삭제 |

> 상세 요청/응답 형식은 `docs/api.md` 또는 Swagger UI(`/docs`) 참고

---

## 데이터 모델

### accounts 테이블

| 컬럼 | 타입 | 설명 |
|------|------|------|
| `id` | INTEGER PK | 자동 증가 |
| `name` | STRING | 이름 |
| `email` | STRING UNIQUE | 이메일 (로그인 키) |
| `password` | STRING | 비밀번호 (bcrypt 해시) |
| `phone` | STRING NULL | 전화번호 |
| `gender` | STRING NULL | `male` / `female` / `other` |
| `isstaff` | BOOLEAN | 스태프 권한 |
| `isadmin` | BOOLEAN | 관리자 권한 |
| `created` | INTEGER | 생성 Unix timestamp |
| `modified` | INTEGER | 수정 Unix timestamp |

### memos 테이블

| 컬럼 | 타입 | 설명 |
|------|------|------|
| `id` | INTEGER PK | 자동 증가 |
| `subject` | STRING | 제목 |
| `content` | STRING NULL | 내용 |
| `type` | STRING | `event` / `todo` / `diary` |
| `year` | INTEGER | 연도 |
| `month` | INTEGER | 월 |
| `day` | INTEGER | 일 |
| `user_id` | INTEGER FK | accounts.id 참조 |

> 계정 삭제 시 해당 계정의 메모도 cascade 삭제됨

---

## 페이지 라우팅

| 경로 | 페이지 | 인증 |
|------|--------|------|
| `/login` | 로그인 | — |
| `/signup` | 회원가입 | — |
| `/find-account` | 이메일 찾기 / 비밀번호 재설정 | — |
| `/` | 홈 (메모 목록) | ✅ |
| `/mypage` | 마이페이지 | ✅ |
| `/delete-account` | 계정 삭제 확인 | ✅ |
| `/admin` | 관리자 페이지 | ✅ staff / admin |

---

## 테스트 데이터 생성

계정 10개와 계정별 메모 9개(이벤트 3 · 할일 3 · 일기 3)를 자동 생성한다.

```bash
# 의존성 설치 (최초 1회)
pip install requests

cd test

# 서버 연결 확인
python seed_test_data.py --check

# 데이터 생성
python seed_test_data.py
```

> 백엔드 서버가 실행 중이어야 한다.

---

## 인증

MYMO는 쿠키 기반 JWT 인증을 사용한다.

| 항목 | 내용 |
|------|------|
| 토큰 방식 | JWT (HS256 서명) |
| 전달 방식 | `HttpOnly` 쿠키 (`mymo_token`) |
| 만료 | 7일 |
| 비밀번호 | bcrypt 해시 저장 |

로그인 성공 시 서버가 `Set-Cookie` 헤더로 JWT를 발급한다. 이후 모든 인증 필요 요청에 쿠키가 자동 첨부된다. 프론트엔드는 `credentials: 'include'`로 fetch를 호출한다.

로그아웃 시 서버가 쿠키를 삭제하며, localStorage 세션(비밀번호 없는 UI 상태값)도 함께 제거된다.
