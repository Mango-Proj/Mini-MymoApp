# API 문서

**프로젝트명:** MYMO  
**버전:** 1.0  
**작성일:** 2026-05-22  
**Base URL:** `http://localhost:8000`  
**Swagger UI:** `http://localhost:8000/docs`

---

## 공통 사항

### 요청 헤더

```
Content-Type: application/json
```

인증이 필요한 엔드포인트는 요청 시 쿠키(`mymo_token`)가 자동 첨부되어야 한다. 프론트엔드는 모든 fetch 요청에 `credentials: 'include'`를 포함한다.

### 응답 형식

모든 응답은 JSON 형식이다.

### 오류 응답 형식

```json
{
  "detail": "오류 메시지"
}
```

### HTTP 상태 코드

| 코드 | 의미 |
|------|------|
| `200` | 요청 성공 |
| `400` | 잘못된 요청 (유효하지 않은 ID, 중복 데이터 등) |
| `401` | 인증 실패 (쿠키 없음 또는 토큰 유효하지 않음) |
| `403` | 권한 없음 (staff/admin 전용 엔드포인트) |
| `422` | 요청 본문 유효성 검사 실패 (Pydantic) |

### 인증 필요 여부

🔓 공개 엔드포인트 (쿠키 불필요): `POST /account`, `POST /account/login`, `POST /account/find-email`, `POST /account/reset-password-verify`, `POST /account/reset-password-complete`

🔒 인증 필요: 그 외 모든 엔드포인트

🛡️ Staff/Admin 전용: `GET /account`, `GET /memo`

---

## 계정 API

### GET /account
전체 계정 목록을 조회한다.

**응답**
```json
{
  "message": "get all accounts successfully",
  "account": [
    {
      "id": 1,
      "name": "홍길동",
      "email": "user@example.com",
      "phone": "010-1234-5678",
      "gender": "male",
      "isstaff": false,
      "isadmin": false,
      "created": 1700000000,
      "modified": 0
    }
  ]
}
```

---

### POST /account
새 계정을 생성한다 (회원가입).

**요청 본문**
```json
{
  "name": "홍길동",
  "email": "user@example.com",
  "password": "password123",
  "phone": "010-1234-5678",
  "gender": "male"
}
```

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| `name` | string | ✅ | 이름 |
| `email` | string | ✅ | 이메일 |
| `password` | string | ✅ | 비밀번호 |
| `phone` | string | ✅ | 전화번호 (`010-XXXX-XXXX`) |
| `gender` | string | ✅ | 성별 (`male` / `female` / `other` / `""`) |

**응답**
```json
{
  "message": "create user account successfully",
  "account": {
    "id": 1,
    "name": "홍길동",
    "email": "user@example.com",
    "phone": "010-1234-5678",
    "gender": "male",
    "isstaff": false,
    "isadmin": false,
    "created": 1700000000,
    "modified": 0
  }
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `EMAIL ALREADY EXISTS` | 이미 가입된 이메일 |

---

### GET /account/{user_id}
특정 계정을 조회한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**응답**
```json
{
  "message": "get user 1 account successfully",
  "account": {
    "id": 1,
    "name": "홍길동",
    "email": "user@example.com",
    "phone": "010-1234-5678",
    "gender": "male",
    "isstaff": false,
    "isadmin": false,
    "created": 1700000000,
    "modified": 0
  }
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID USER ID` | 해당 ID의 계정이 없음 |

---

### PUT /account/{user_id}
계정 정보를 수정한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**요청 본문** (모든 필드 선택, null 전달 시 미변경)
```json
{
  "phone": "010-9999-8888",
  "gender": "female",
  "isstaff": false,
  "isadmin": false
}
```

| 필드 | 타입 | 설명 |
|------|------|------|
| `phone` | string \| null | 전화번호 |
| `gender` | string \| null | 성별 |
| `isstaff` | bool \| null | 스태프 권한 |
| `isadmin` | bool \| null | 관리자 권한 |

**응답**
```json
{
  "message": "put user 1 account successfully",
  "account": { ... }
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID USER ID` | 해당 ID의 계정이 없음 |

---

### DELETE /account/{user_id}
계정을 삭제한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**응답**
```json
{
  "message": "delete user 1 account successfully"
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID USER ID` | 해당 ID의 계정이 없음 |

---

### POST /account/find-email
이름과 전화번호로 가입된 이메일을 조회한다.

**요청 본문**
```json
{
  "name": "홍길동",
  "phone": "010-1234-5678"
}
```

**응답**
```json
"user@example.com"
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID REQUEST: name and phone` | 일치하는 계정 없음 |

---

### POST /account/reset-password-verify
이름과 이메일로 본인을 확인하고 user_id를 반환한다.

**요청 본문**
```json
{
  "name": "홍길동",
  "email": "user@example.com"
}
```

**응답**
```json
{
  "message": "reset password verify successfully",
  "user_id": 1
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID REQUEST: name and email` | 일치하는 계정 없음 |

---

### POST /account/reset-password-complete
비밀번호를 변경한다.

**쿼리 파라미터**

| 파라미터 | 타입 | 필수 | 설명 |
|----------|------|------|------|
| `user_id` | int | ✅ | 계정 ID |
| `newpassword` | string | ✅ | 새 비밀번호 |

**요청 예시**
```
POST /account/reset-password-complete?user_id=1&newpassword=newpass123
```

**응답**
```json
{
  "message": "reset password successfully"
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID USER ID` | 해당 ID의 계정이 없음 |

---

### GET /account/me
현재 로그인한 사용자의 계정 정보를 반환한다.

**응답**
```json
{
  "message": "get current user successfully",
  "account": {
    "id": 1,
    "name": "홍길동",
    "email": "user@example.com",
    "phone": "010-1234-5678",
    "gender": "male",
    "isstaff": false,
    "isadmin": false,
    "created": 1700000000,
    "modified": 0
  }
}
```

---

### POST /account/login
이메일과 비밀번호로 로그인한다.

**요청 본문**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**응답**
```json
{
  "message": "login successfully",
  "user_id": 1,
  "account": {
    "id": 1,
    "name": "홍길동",
    "email": "user@example.com",
    "phone": "010-1234-5678",
    "gender": "male",
    "isstaff": false,
    "isadmin": false,
    "created": 1700000000,
    "modified": 0
  }
}
```

로그인 성공 시 응답 헤더에 `Set-Cookie: mymo_token=<JWT>; HttpOnly; SameSite=Lax; Max-Age=604800`가 포함된다.

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID EMAIL OR PASSWORD` | 이메일 또는 비밀번호 불일치 |

---

### POST /account/logout
로그아웃을 처리한다.

**응답**
```json
{
  "message": "logout successfully"
}
```

---

## 메모 API

### GET /memo
전체 메모 목록을 조회한다.

**응답**
```json
{
  "message": "get all memos successfully",
  "data": [
    {
      "id": 1,
      "subject": "메모 제목",
      "content": "메모 내용",
      "type": "event",
      "year": 2025,
      "month": 5,
      "day": 22,
      "user_id": 1
    }
  ]
}
```

---

### GET /memo/{memo_id}
특정 메모를 조회한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `memo_id` | int | 메모 ID |

**응답**
```json
{
  "id": 1,
  "subject": "메모 제목",
  "content": "메모 내용",
  "type": "event",
  "year": 2025,
  "month": 5,
  "day": 22,
  "user_id": 1
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID MEMO ID` | 해당 ID의 메모가 없음 |

---

### PUT /memo/{memo_id}
메모를 수정한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `memo_id` | int | 메모 ID |

**요청 본문** (모든 필드 선택, null 전달 시 미변경)
```json
{
  "subject": "수정된 제목",
  "content": "수정된 내용"
}
```

**응답**
```json
{
  "message": "put memo 1 successfully",
  "data": {
    "id": 1,
    "subject": "수정된 제목",
    "content": "수정된 내용",
    "type": "event",
    "year": 2025,
    "month": 5,
    "day": 22,
    "user_id": 1
  }
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID MEMO ID` | 해당 ID의 메모가 없음 |

---

### DELETE /memo/{memo_id}
특정 메모를 삭제한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `memo_id` | int | 메모 ID |

**응답**
```json
{
  "message": "delete memo 1 successfully"
}
```

**오류**

| 코드 | detail | 발생 조건 |
|------|--------|----------|
| `400` | `INVALID MEMO ID` | 해당 ID의 메모가 없음 |

---

### GET /memo/user/{user_id}
특정 사용자의 메모 목록을 조회한다.  
날짜는 `YYYY/MM/DD` 문자열 형식으로 반환된다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**응답**
```json
{
  "message": "get user memo successfully",
  "data": [
    {
      "id": 1,
      "subject": "메모 제목",
      "type": "event",
      "date": "2025/05/22"
    }
  ]
}
```

> `id` 필드는 메모 상세 조회(`GET /memo/{memo_id}`) 호출에 사용한다.

---

### POST /memo/user/{user_id}
특정 사용자의 메모를 생성한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**요청 본문**
```json
{
  "memotype": "event",
  "subject": "메모 제목",
  "content": "메모 내용",
  "year": 2025,
  "month": 5,
  "day": 22
}
```

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| `memotype` | string | ✅ | `event` / `todo` / `diary` |
| `subject` | string | ✅ | 메모 제목 |
| `content` | string | ✅ | 메모 내용 (빈 문자열 허용) |
| `year` | int | ✅ | 연도 |
| `month` | int | ✅ | 월 |
| `day` | int | ✅ | 일 |

**응답**
```json
{
  "message": "create user 1 memo successfully",
  "data": {
    "id": 1,
    "subject": "메모 제목",
    "content": "메모 내용",
    "type": "event",
    "year": 2025,
    "month": 5,
    "day": 22,
    "user_id": 1
  }
}
```

---

### DELETE /memo/user/{user_id}
특정 사용자의 메모를 전부 삭제한다.

**경로 파라미터**

| 파라미터 | 타입 | 설명 |
|----------|------|------|
| `user_id` | int | 계정 ID |

**응답**
```json
{
  "message": "delete user 1 all memos successfully"
}
```

---

## 엔드포인트 목록 요약

| 메서드 | 경로 | 설명 |
|--------|------|------|
| `GET` | `/account` | 전체 계정 목록 조회 |
| `POST` | `/account` | 계정 생성 |
| `GET` | `/account/{user_id}` | 계정 단건 조회 |
| `PUT` | `/account/{user_id}` | 계정 수정 |
| `DELETE` | `/account/{user_id}` | 계정 삭제 |
| `POST` | `/account/find-email` | 이메일 찾기 |
| `POST` | `/account/reset-password-verify` | 비밀번호 재설정 본인 확인 |
| `POST` | `/account/reset-password-complete` | 비밀번호 변경 |
| `POST` | `/account/login` | 로그인 |
| `POST` | `/account/logout` | 로그아웃 |
| `GET` | `/account/me` | 현재 로그인 사용자 조회 |
| `GET` | `/memo` | 전체 메모 목록 조회 |
| `GET` | `/memo/{memo_id}` | 메모 단건 조회 |
| `PUT` | `/memo/{memo_id}` | 메모 수정 |
| `DELETE` | `/memo/{memo_id}` | 메모 삭제 |
| `GET` | `/memo/user/{user_id}` | 사용자별 메모 목록 조회 |
| `POST` | `/memo/user/{user_id}` | 메모 생성 |
| `DELETE` | `/memo/user/{user_id}` | 사용자 메모 전체 삭제 |
