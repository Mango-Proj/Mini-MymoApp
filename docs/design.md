# 시스템 설계서

**프로젝트명:** MYMO  
**버전:** 1.0  
**작성일:** 2026-05-22

---

## 1. 시스템 아키텍처

```
┌─────────────────────────────┐       HTTP (REST)      ┌──────────────────────────────┐
│         Frontend            │ ─────────────────────► │         Backend              │
│   React 18 + Vite 5         │                         │   FastAPI + Uvicorn          │
│   localhost:3000            │ ◄───────────────────── │   localhost:8000             │
└─────────────────────────────┘       JSON 응답          └──────────────┬───────────────┘
                                                                        │ SQLAlchemy ORM
                                                          ┌─────────────▼───────────────┐
                                                          │         SQLite DB            │
                                                          │        mymo.db               │
                                                          │  accounts / memos 테이블     │
                                                          └─────────────────────────────┘
```

---

## 2. 백엔드 구조

### 2.1 레이어 구성

```
backend/
├── .env                       # DATABASE_URL 설정
├── main.py                    # FastAPI 앱 생성, CORS 설정, 라우터 등록, DB 테이블 초기화
├── requirements.txt
└── app/
    ├── database/
    │   └── database.py        # SQLAlchemy 엔진, 세션, Base, get_db
    ├── models/
    │   ├── account.py         # Account SQLAlchemy ORM 모델 (accounts 테이블)
    │   └── memo.py            # Memo SQLAlchemy ORM 모델 (memos 테이블)
    ├── schemas/
    │   ├── account.py         # 계정 관련 Pydantic 스키마 (Input / Read)
    │   └── memo.py            # 메모 관련 Pydantic 스키마 (Input / Read)
    ├── core/
    │   └── auth.py            # JWT 생성·검증, 인증 의존성 (get_current_user 등)
    ├── crud/
    │   ├── account.py         # 계정 DB CRUD 함수
    │   └── memo.py            # 메모 DB CRUD 함수
    └── routers/
        ├── account.py         # /account 엔드포인트 정의
        └── memo.py            # /memo 엔드포인트 정의
```

### 2.2 요청 처리 흐름

```
HTTP 요청
    │
    ▼
main.py (CORS 미들웨어)
    │
    ▼
APIRouter (account / memo)
    │
    ├── Pydantic 스키마 유효성 검사
    │
    ├── 인증 의존성 주입 (Depends(get_current_user))  ← 쿠키에서 JWT 검증
    │
    ├── DB 세션 주입 (Depends(get_db))
    │
    ├── CRUD 함수 호출 (SQLAlchemy)
    │
    └── Pydantic Read 스키마로 직렬화 후 응답
```

### 2.3 CORS 설정

```python
allow_origins     = ['http://localhost:3000']
allow_credentials = True
allow_methods     = ['*']
allow_headers     = ['*']
```

---

## 3. 프론트엔드 구조

### 3.1 디렉토리 구성

```
frontend/src/
├── main.jsx          # ReactDOM 렌더링 진입점
├── App.jsx           # BrowserRouter + 전체 라우팅 정의
├── auth.js           # localStorage 세션 관리 유틸리티
├── api.js            # 백엔드 API 호출 함수 모음
├── index.css         # 전체 디자인 시스템 (CSS 변수, 컴포넌트 스타일)
└── pages/
    ├── LoginPage.jsx
    ├── SignupPage.jsx
    ├── FindAccountPage.jsx
    ├── HomePage.jsx
    ├── MyPage.jsx
    ├── DeleteAccountPage.jsx
    └── AdminPage.jsx
```

### 3.2 라우팅 구조

```
/                   → HomePage        [Private]
/login              → LoginPage       [Public]
/signup             → SignupPage      [Public]
/find-account       → FindAccountPage [Public]
/mypage             → MyPage          [Private]
/delete-account     → DeleteAccountPage [Private]
/admin              → AdminPage       [Private + Staff/Admin]
*                   → redirect to /
```

**Private Route 처리:**  
`Auth.isLoggedIn()` 반환값이 false이면 `<Navigate to="/login" replace />`로 리다이렉트.

### 3.3 상태 관리

별도 전역 상태 관리 라이브러리 없이 React의 `useState` / `useEffect` / `useCallback`을 사용한다.

| 페이지 | 주요 상태 |
|--------|----------|
| HomePage | `memos[]`, `view`, `calDate`, `detailMemo`, `showDetail`, `showCreate` |
| MyPage | `account`, `view('menu'/'edit'/'pw')`, 각 폼 필드 및 알림 |
| AdminPage | `allMemos[]`, `allAccounts[]`, `accountMap{}`, `tab`, `isAdminUser` |
| FindAccountPage | `tab`, 이메일찾기 폼, 비밀번호재설정 `step(1/2)` |

---

## 4. 데이터 모델

### 4.1 accounts 테이블

| 컬럼 | 타입 | 제약 | 설명 |
|------|------|------|------|
| `id` | INTEGER | PK, auto-increment | 계정 ID |
| `name` | STRING | NOT NULL | 이름 |
| `email` | STRING | UNIQUE, NOT NULL | 이메일 (로그인 키) |
| `password` | STRING | NOT NULL | 비밀번호 (bcrypt 해시) |
| `phone` | STRING | NULL | 전화번호 (`010-XXXX-XXXX`) |
| `gender` | STRING | NULL | 성별 (`male`/`female`/`other`) |
| `isstaff` | BOOLEAN | default=False | 스태프 권한 여부 |
| `isadmin` | BOOLEAN | default=False | 관리자 권한 여부 |
| `created` | INTEGER | NOT NULL | 생성 Unix timestamp |
| `modified` | INTEGER | default=0 | 수정 Unix timestamp (0이면 미수정) |

### 4.2 memos 테이블

| 컬럼 | 타입 | 제약 | 설명 |
|------|------|------|------|
| `id` | INTEGER | PK, auto-increment | 메모 ID |
| `subject` | STRING | NOT NULL | 제목 (최대 100자) |
| `content` | STRING | NULL | 내용 |
| `type` | STRING | NOT NULL | 유형 (`event`/`todo`/`diary`) |
| `year` | INTEGER | NOT NULL | 연도 |
| `month` | INTEGER | NOT NULL | 월 |
| `day` | INTEGER | NOT NULL | 일 |
| `user_id` | INTEGER | FK → accounts.id | 작성자 계정 ID |

**관계:** Account → Memo 는 1:N. 계정 삭제 시 해당 계정의 메모도 cascade 삭제된다.

### 4.3 인증 토큰 (HttpOnly 쿠키)

| 항목 | 내용 |
|------|------|
| 쿠키 이름 | `mymo_token` |
| 알고리즘 | HS256 |
| 만료 | 7일 |
| 속성 | `HttpOnly`, `SameSite=Lax` |
| 서명 키 | `.env`의 `SECRET_KEY` |

JWT 페이로드: `{ "sub": "<user_id>", "exp": <unix_timestamp> }`

인증 의존성 계층:
- `get_current_user` — 쿠키에서 토큰 추출 및 검증 (401 반환)
- `get_staff_user` — `get_current_user` + `isstaff || isadmin` 확인 (403 반환)
- `get_admin_user` — `get_current_user` + `isadmin` 확인 (403 반환)

### 4.4 UI 세션 (localStorage)

인증 토큰과 별개로, UI 상태용 비민감 데이터를 localStorage에 저장한다.

키: `mymo_session`

```json
{
  "userId":  <int>,
  "name":    <string>,
  "email":   <string>,
  "isstaff": <bool>,
  "isadmin": <bool>
}
```

---

## 5. 주요 기능 시퀀스

### 5.1 로그인

```
Browser                    Frontend                     Backend
   │                           │                            │
   │──── 이메일/비밀번호 입력 ────►│                            │
   │                           │──── POST /account/login ───►│
   │                           │         { email, password } │ bcrypt 검증
   │                           │◄─── { user_id, account }  ──│ Set-Cookie: mymo_token (HttpOnly)
   │                           │ localStorage에 UI 세션 저장  │
   │◄─── / (홈) 리다이렉트 ──────│                            │
```

### 5.2 메모 작성

```
Browser                    Frontend                     Backend
   │                           │                            │
   │──── "새 메모" 버튼 클릭 ────►│                            │
   │◄─── 작성 모달 표시 ──────────│                            │
   │                           │                            │
   │──── 폼 제출 ────────────────►│                            │
   │                           │──── POST /memo/user/{id} ──►│
   │                           │◄─── 생성된 메모 데이터 ────────│
   │◄─── 모달 닫힘 + 목록 갱신 ──│                            │
```

### 5.3 계정 삭제

```
Browser                    Frontend                     Backend
   │                           │                            │
   │──── 계정 삭제 동의 + 버튼 ──►│                            │
   │                           │──── DELETE /memo/user/{id} ─►│
   │                           │◄─── 메모 전체 삭제 완료 ───────│
   │                           │──── DELETE /account/{id} ───►│
   │                           │◄─── 계정 삭제 완료 ────────────│
   │                           │ localStorage 세션 삭제
   │◄─── /login 리다이렉트 ──────│                            │
```

### 5.4 관리자 페이지 진입

```
Browser                    Frontend                     Backend
   │                           │                            │
   │──── /admin 접근 ───────────►│                            │
   │                           │──── GET /account/{id} ─────►│ (권한 재검증)
   │                           │◄─── { isstaff, isadmin } ───│
   │                           │ isstaff/isadmin 아니면 / 리다이렉트
   │                           │──── GET /memo ─────────────►│
   │                           │──── GET /account ───────────►│ (병렬 호출)
   │                           │◄─── 전체 메모 + 전체 계정 ────│
   │◄─── 관리자 페이지 렌더링 ───│                            │
```

---

## 6. API 모듈 (`src/api.js`)

모든 HTTP 요청은 공통 `request(method, path, body)` 함수를 통해 처리된다.

```
request()
  ├── fetch() 호출
  ├── res.json() 파싱
  ├── !res.ok → throw new Error(json.detail)
  └── 정상 응답 반환
```

응답 `detail` 필드가 없으면 기본 메시지 "요청에 실패했습니다."를 사용한다.

---

## 7. 디자인 시스템

`src/index.css`에 CSS 커스텀 프로퍼티(변수)로 디자인 토큰을 정의한다.

| 변수 | 값 | 용도 |
|------|----|------|
| `--c-primary` | `#4f46e5` | 주요 액션 버튼, 링크 강조 |
| `--c-primary-h` | `#4338ca` | 호버 상태 |
| `--c-text` | `#111827` | 기본 텍스트 |
| `--c-muted` | `#6b7280` | 보조 텍스트 |
| `--c-border` | `#e5e7eb` | 테두리 |
| `--c-bg` | `#f3f4f6` | 페이지 배경 |
| `--c-surface` | `#ffffff` | 카드·모달 배경 |
| `--c-error` | `#ef4444` | 오류, 삭제 버튼 |
| `--c-success` | `#10b981` | 성공 알림 |
| `--radius` | `10px` | 기본 모서리 반경 |
| `--shadow` | `0 1px 4px … ` | 카드·모달 그림자 |
