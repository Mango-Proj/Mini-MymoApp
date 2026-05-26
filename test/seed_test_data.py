#!/usr/bin/env python3
"""
MYMO 테스트 데이터 생성 스크립트

계정 10개와 계정별 메모 9개(이벤트 3 + 할일 3 + 일기 3)를 생성한다.

사용법:
    python seed_test_data.py            # 데이터 생성
    python seed_test_data.py --check    # 서버 연결 확인만
"""

import sys

try:
    import requests
except ImportError:
    print("[ERROR] requests 라이브러리가 필요합니다: pip install requests")
    sys.exit(1)

BASE_URL = "http://localhost:8000"

# ── 테스트 데이터 ────────────────────────────────────────────────────────────
# 계정 10개, 각 계정마다 이벤트 3 + 할일 3 + 일기 3 = 9개 메모
# 계정별로 서로 다른 주제를 부여해 내용 중복 방지

TEST_DATA = [
    {
        "account": {
            "name": "김민준", "email": "minjun.kim@test.com",
            "password": "Test1234!", "phone": "010-1001-0001", "gender": "male"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 7,
                "subject": "파이썬 스터디 모임",
                "content": "매주 화요일 저녁 7시 강남 코워킹스페이스에서 진행. 이번 주제는 비동기 프로그래밍."
            },
            {
                "memotype": "event", "year": 2026, "month": 2, "day": 14,
                "subject": "개발자 컨퍼런스 참석",
                "content": "PyConKR 2026 참가. 발표 세션 3개 신청 완료. 네트워킹 파티도 참석 예정."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 21,
                "subject": "팀 해커톤 대회",
                "content": "24시간 해커톤. 주제는 AI 기반 생산성 도구. 팀원 4명과 함께 참가."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 15,
                "subject": "FastAPI 튜토리얼 완주",
                "content": "공식 문서 기반으로 CRUD API 직접 구현해보기. 인증 부분까지 완료 목표."
            },
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 28,
                "subject": "알고리즘 문제 50개 풀기",
                "content": "백준 골드 난이도 기준. 다이나믹 프로그래밍과 그래프 탐색 위주로 선별."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 10,
                "subject": "포트폴리오 깃허브 정리",
                "content": "README 작성, 프로젝트 설명 추가, 스크린샷 업로드. 채용 지원 전에 완료 필요."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 1, "day": 22,
                "subject": "첫 오픈소스 기여 후기",
                "content": "오늘 드디어 첫 PR이 머지됐다. 사소한 버그 수정이었지만 컨트리뷰터가 된 기분이 정말 뿌듯하다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 5,
                "subject": "사이드 프로젝트 런칭 소감",
                "content": "6개월간 틈틈이 개발한 프로젝트를 드디어 배포했다. 사용자 반응이 기대된다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 4, "day": 18,
                "subject": "번아웃 극복 기록",
                "content": "지난 2주간 슬럼프였다. 억지로 코딩하지 않고 쉬기로 했다. 오늘부터 다시 조금씩 시작해봐야지."
            },
        ]
    },
    {
        "account": {
            "name": "이서연", "email": "seoyeon.lee@test.com",
            "password": "Test1234!", "phone": "010-1001-0002", "gender": "female"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 11,
                "subject": "이탈리안 쿠킹 클래스",
                "content": "마포구 요리학원 원데이 파스타 클래스. 재료 준비 없이 참가 가능. 앞치마 지참."
            },
            {
                "memotype": "event", "year": 2026, "month": 2, "day": 20,
                "subject": "친구 집들이 파티",
                "content": "지현이 신혼집 집들이. 선물로 주방 용품 세트 준비. 저녁 6시 30분 방문."
            },
            {
                "memotype": "event", "year": 2026, "month": 4, "day": 5,
                "subject": "채식 요리 페스티벌 참가",
                "content": "성수동 팝업 행사. 국내 셰프들의 비건 요리 시연과 시식 체험 프로그램 참여."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 25,
                "subject": "할머니 김치찌개 레시피 정리",
                "content": "할머니께 배운 황금 레시피를 블로그에 올리기. 사진 촬영 포함. 돼지고기 비율 꼭 기록."
            },
            {
                "memotype": "todo", "year": 2026, "month": 3, "day": 8,
                "subject": "주방 살림 교체 목록",
                "content": "낡은 프라이팬 2개 교체, 실리콘 스패츌라 구매, 향신료 통 세트 주문. 총 예산 15만원 이내."
            },
            {
                "memotype": "todo", "year": 2026, "month": 5, "day": 2,
                "subject": "냉장고 식재료 정리",
                "content": "유통기한 지난 것 제거, 채소 칸 정리, 소스류 분류. 주말 장볼 목록도 함께 작성."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 2, "day": 8,
                "subject": "수플레 팬케이크 성공",
                "content": "유튜브 보고 도전한 수플레 팬케이크 3번 실패 끝에 드디어 성공. 폭신한 식감이 감동적이었다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 27,
                "subject": "망원시장 나들이",
                "content": "오랜만에 망원시장에 갔다. 신선한 채소와 생선을 저렴하게 샀다. 시장 특유의 활기가 좋았다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 15,
                "subject": "혼밥 메뉴 고민의 날",
                "content": "오늘따라 뭘 먹을지 한참 고민하다 결국 계란볶음밥. 단순한 게 최고다."
            },
        ]
    },
    {
        "account": {
            "name": "박도현", "email": "dohyun.park@test.com",
            "password": "Test1234!", "phone": "010-1001-0003", "gender": "male"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 3,
                "subject": "헬스장 PT 등록",
                "content": "3개월 PT 20회권 등록 완료. 트레이너 이상훈. 월수금 오전 7시 고정 스케줄."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 15,
                "subject": "춘천 마라톤 10km 참가",
                "content": "참가번호 A-342. 새벽 6시 출발이라 전날 일찍 자기. 보조 배터리 챙기기."
            },
            {
                "memotype": "event", "year": 2026, "month": 4, "day": 22,
                "subject": "하타 요가 원데이 클래스",
                "content": "홍대 요가 스튜디오. 스트레칭 위주 입문반. 요가 매트 대여 가능. 편한 복장으로."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 18,
                "subject": "단백질 식단 계획 세우기",
                "content": "체중 80kg 목표 기준 하루 단백질 160g 섭취 계획. 닭가슴살, 계란, 두부 위주 식단 구성."
            },
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 10,
                "subject": "러닝화 교체",
                "content": "현재 신발 800km 초과 사용. 아식스 젤카야노 신형 구매 예정. 발볼 넓은 타입으로."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 1,
                "subject": "인바디 체성분 측정 예약",
                "content": "3개월 운동 후 체성분 재측정. 골격근량과 체지방률 변화 확인. 측정 기기 있는 센터 방문."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 2, "day": 18,
                "subject": "5km 개인 최고 기록 갱신",
                "content": "오늘 5km를 22분 30초에 완주. 지난 달보다 1분 30초 단축. 꾸준히 하면 되는구나 싶다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 30,
                "subject": "운동 건너뛴 날",
                "content": "야근 후 너무 피곤해서 운동을 쉬었다. 하루 쉬는 것도 회복이라 생각하기로 했다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 8,
                "subject": "플랭크 5분 달성",
                "content": "드디어 플랭크 5분 돌파. 3개월 전엔 1분도 힘들었는데. 코어 운동의 효과를 확실히 느낀다."
            },
        ]
    },
    {
        "account": {
            "name": "최지우", "email": "jiwoo.choi@test.com",
            "password": "Test1234!", "phone": "010-1001-0004", "gender": "female"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 2, "day": 7,
                "subject": "제주도 3박 4일 여행 출발",
                "content": "한라산 등반, 성산일출봉, 협재해수욕장 일정. 렌트카 예약 완료. 숙소: 한림 게스트하우스."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 28,
                "subject": "부산 당일치기 여행",
                "content": "광안리 해변, 감천문화마을, 국제시장 코스. KTX 왕복 예약. 밀면 꼭 먹기."
            },
            {
                "memotype": "event", "year": 2026, "month": 5, "day": 3,
                "subject": "유럽 배낭여행 출발",
                "content": "파리→암스테르담→베를린 2주 코스. 유레일패스 구매 완료. 환전 500유로 준비."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 20,
                "subject": "여행용 캐리어 구매",
                "content": "28인치 하드케이스 캐리어. 비행기 화물칸 기준. 가벼운 소재로 선택. 예산 15만원 이내."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 15,
                "subject": "여행자 보험 가입",
                "content": "유럽 여행 기간 포함 2주 여행자 보험 가입. 의료비, 분실물 보상 포함 플랜으로."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 25,
                "subject": "유럽 유심 주문",
                "content": "유럽 15일 데이터 무제한 유심 주문. 출발 3일 전까지 수령 확인 필요."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 2, "day": 9,
                "subject": "한라산 등반 후기",
                "content": "성판악 코스로 정상까지 올랐다. 눈 덮인 백록담은 숨막히게 아름다웠다. 다리는 아프지만 후회 없다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 28,
                "subject": "감천문화마을에서 길을 잃다",
                "content": "좁고 구불구불한 골목에서 지도 없이 헤맸다. 덕분에 예쁜 벽화들을 많이 발견했다. 오히려 좋았다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 4,
                "subject": "파리 첫날 밤 에펠탑",
                "content": "에펠탑 야경을 직접 보니 사진으로 보던 것과 달리 훨씬 크고 반짝였다. 혼자라 더 특별하게 느껴졌다."
            },
        ]
    },
    {
        "account": {
            "name": "정우진", "email": "woojin.jung@test.com",
            "password": "Test1234!", "phone": "010-1001-0005", "gender": "male"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 30,
                "subject": "북클럽 정기 모임",
                "content": "이번 달 책: 채사장의 지대넓얕. 줌 온라인 모임 저녁 9시. 발표자 순서 3번째."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 11,
                "subject": "구립도서관 독서 토론",
                "content": "인문학 독서 토론 월 1회 운영. 이번 주제는 근대 철학 입문. 사전 독서 완료 필요."
            },
            {
                "memotype": "event", "year": 2026, "month": 4, "day": 17,
                "subject": "김영하 작가 사인회",
                "content": "신작 출간 기념 사인회. 교보문고 강남점. 사인 받을 책 2권 미리 구매 완료."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 2,
                "subject": "올해 독서 목표 50권 계획",
                "content": "장르별 배분: 소설 20, 인문 10, 자기계발 10, 과학 5, 에세이 5. 월 4~5권 페이스 유지."
            },
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 22,
                "subject": "읽은 책 중고 판매",
                "content": "재독 의향 없는 책 30권 선별. 알라딘 중고 매입 또는 중고나라 활용. 공간 확보 목적."
            },
            {
                "memotype": "todo", "year": 2026, "month": 5, "day": 10,
                "subject": "독서 노트 노션으로 이전",
                "content": "종이 노트에 적어둔 독서 메모를 노션으로 이전. 책 제목, 핵심 문장, 느낀점 형식으로 정리."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 2, "day": 5,
                "subject": "밤새 읽은 이방인",
                "content": "카뮈의 이방인을 한 번에 다 읽었다. 뫼르소의 무감각함이 오히려 공감됐다. 오랜만의 몰입독서."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 19,
                "subject": "통산 100번째 책",
                "content": "기록을 세어보니 오늘 읽은 책이 통산 100번째. 책 읽기를 습관으로 만든 스스로가 대견하다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 4, "day": 29,
                "subject": "중도 포기한 책",
                "content": "세계사를 바꾼 12가지 신소재를 절반에서 포기했다. 억지로 읽는 것보단 다음 기회에. 다음 책으로 넘어간다."
            },
        ]
    },
    {
        "account": {
            "name": "강하은", "email": "haeun.kang@test.com",
            "password": "Test1234!", "phone": "010-1001-0006", "gender": "female"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 2, "day": 26,
                "subject": "새소년 인디 공연 관람",
                "content": "홍대 클럽 FF에서 새소년 공연. 친구 3명과 함께. 공연 전 저녁 식사도 같이 하기로."
            },
            {
                "memotype": "event", "year": 2026, "month": 4, "day": 9,
                "subject": "후배 개인 미술 전시 오프닝",
                "content": "대학 후배 첫 개인전 오프닝 파티 참석. 인사동 갤러리. 작품 구매도 고려 중."
            },
            {
                "memotype": "event", "year": 2026, "month": 5, "day": 16,
                "subject": "구민 문화센터 피아노 발표회",
                "content": "상반기 발표회. 쇼팽 녹턴 2번 연주 예정. 가족 초대. 드레스 코드: 정장."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 13,
                "subject": "쇼팽 악보 프린트 및 제본",
                "content": "쇼팽 녹턴 1~3번 악보 출력. 바흐 인벤션 2성부도 포함. 제본 형태로 정리해두기."
            },
            {
                "memotype": "todo", "year": 2026, "month": 3, "day": 4,
                "subject": "기타 줄 교체",
                "content": "통기타 1번, 6번 줄 끊어짐. 다다리오 EJ16 세트 구매. 교체 후 조율 필수."
            },
            {
                "memotype": "todo", "year": 2026, "month": 5, "day": 7,
                "subject": "수채화 물감 보충",
                "content": "번트 시에나, 코발트 블루, 카드뮴 옐로우 소진. 신한 전문가용으로 재구매. 16호 붓도 추가."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 1, "day": 28,
                "subject": "6개월 만에 곡 완성",
                "content": "작년 말부터 틈틈이 작곡하던 피아노 소품이 오늘 완성됐다. 제목은 첫눈. 부끄럽지만 뿌듯하다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 14,
                "subject": "첫 수채화 인물화 도전",
                "content": "오늘 처음으로 사람 얼굴을 수채화로 그렸다. 비율이 안 맞지만 시작이 반이라 했다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 4, "day": 30,
                "subject": "홍대 버스킹 첫 경험",
                "content": "홍대 걷고싶은거리에서 처음으로 버스킹을 했다. 지나가던 분이 동전을 넣어주셨다. 얼굴이 빨개졌다."
            },
        ]
    },
    {
        "account": {
            "name": "조시현", "email": "sihyun.cho@test.com",
            "password": "Test1234!", "phone": "010-1001-0007", "gender": "male"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 16,
                "subject": "사내 멘토링 프로그램 시작",
                "content": "멘토: 김부장님. 격주 목요일 30분 면담. 커리어 목표 설정부터 시작 예정."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 2,
                "subject": "팀장 승진 환영식",
                "content": "소회의실에서 팀원들과 간단한 파티. 케이크와 음료 준비. 공식 발표는 다음 주 미팅에서."
            },
            {
                "memotype": "event", "year": 2026, "month": 5, "day": 20,
                "subject": "직무 교육 아카데미 수료식",
                "content": "기획 실무 아카데미 8주 과정 수료. 수료증 발급. 수강 내용 팀 공유 발표 예정."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 16,
                "subject": "이력서 및 링크드인 업데이트",
                "content": "최근 프로젝트 2건 추가, 스킬셋 최신화, 사진 교체. 링크드인 프로필도 함께 갱신."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 6,
                "subject": "2분기 업무 계획서 작성",
                "content": "KPI 항목 5개 설정, 월별 마일스톤 정리. 팀장 보고 전 초안 완성. 마감 이번 주 금요일."
            },
            {
                "memotype": "todo", "year": 2026, "month": 5, "day": 12,
                "subject": "주간 보고서 자동화 스크립트",
                "content": "엑셀 자동 취합 파이썬 스크립트 작성. openpyxl 활용. 30분 작업을 5분으로 단축 목표."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 5,
                "subject": "팀장 첫날 소감",
                "content": "팀장이 되고 나서 결정해야 할 것들이 이렇게 많은지 몰랐다. 책임감이 크게 느껴지는 하루였다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 4, "day": 23,
                "subject": "야근 후 집에 가는 길",
                "content": "밤 11시에 퇴근하면서 택시 안에서 이 일이 맞는지 잠깐 고민했다. 결국 좋아하니까 계속하는 거겠지."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 22,
                "subject": "팀원 칭찬이 힘이 되다",
                "content": "오늘 발표에서 팀원들이 다 고생했다고 칭찬해줬다. 혼자 한 게 아닌데 팀장으로서 영광이었다."
            },
        ]
    },
    {
        "account": {
            "name": "윤수아", "email": "sua.yoon@test.com",
            "password": "Test1234!", "phone": "010-1001-0008", "gender": "female"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 2, "day": 12,
                "subject": "부모님 결혼 30주년 파티",
                "content": "깜짝 파티 준비. 레스토랑 예약, 케이크 주문, 가족 사진 앨범 제작. 형제들과 역할 분담."
            },
            {
                "memotype": "event", "year": 2026, "month": 4, "day": 13,
                "subject": "조카 첫 돌잔치",
                "content": "뷔페 식당 예약 완료. 돌복 촬영 스튜디오 동행. 선물: 금반지 + 교육 보험 가입."
            },
            {
                "memotype": "event", "year": 2026, "month": 5, "day": 23,
                "subject": "가족 캠핑 여행",
                "content": "가평 캠핑장 예약. 텐트, 바베큐 도구 준비. 가족 6명 2박 3일 일정. 장보기 목록 작성 필요."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 8,
                "subject": "연초 집 대청소",
                "content": "창문 청소, 베란다 정리, 냉장고 청소, 욕실 타일 줄눈 청소. 청소 업체 예약도 검토."
            },
            {
                "memotype": "todo", "year": 2026, "month": 3, "day": 16,
                "subject": "가계부 3개월 정산 및 재조정",
                "content": "지출 분류 정리, 외식비 카테고리 세분화. 월 저축 목표 50만원으로 재조정."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 20,
                "subject": "거실 식물 분갈이",
                "content": "몬스테라, 스킨답서스 분갈이 시기 도래. 흙 구매 후 큰 화분으로 이동. 비료도 추가."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 1, "day": 25,
                "subject": "주말 아침의 조용한 시간",
                "content": "온 가족이 잠든 일요일 아침, 혼자 커피 한 잔 마시며 책을 읽었다. 이런 순간이 참 좋다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 22,
                "subject": "조카랑 공원 산책",
                "content": "조카랑 동네 공원에 갔다. 비눗방울 불고 도토리 주우며 한 시간을 보냈다. 아이 눈에 세상이 신기해 보인다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 17,
                "subject": "오랜만의 가족 외식",
                "content": "오랜만에 다 함께 고깃집에 갔다. 할아버지가 제일 많이 드셨다. 이런 평범한 날이 소중하다."
            },
        ]
    },
    {
        "account": {
            "name": "임재원", "email": "jaewon.lim@test.com",
            "password": "Test1234!", "phone": "010-1001-0009", "gender": "male"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 10,
                "subject": "투자 스터디 모임",
                "content": "매월 첫째 주 토요일 강남역 스터디룸. 이번 달 주제: ETF vs 개별 주식 비교 분석."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 7,
                "subject": "은행 재무설계 상담",
                "content": "노후 자산 배분 계획 검토. 필요 서류: 급여명세서, 보험증서. 오전 10시 예약."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 25,
                "subject": "보유 종목 주주총회 참석",
                "content": "A사 정기 주주총회 직접 참석. 배당 정책 관련 질의 사항 미리 준비해두기."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 28,
                "subject": "비상금 전용 통장 개설",
                "content": "월급 통장과 분리된 비상금 계좌 개설. CMA 또는 파킹 통장 금리 비교 후 선택."
            },
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 24,
                "subject": "보험 구조 점검",
                "content": "실손, 암, 종신 보험 중복 여부 확인. 월 보험료 총합 계산 후 불필요한 것 해지 검토."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 28,
                "subject": "연말정산 서류 준비",
                "content": "의료비, 교육비, 기부금 영수증 수집. 홈택스 공제 항목 사전 조회. 세금환급 최대화 목표."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 2, "day": 3,
                "subject": "미국 주식 첫 매수",
                "content": "드디어 S&P500 ETF를 첫 매수했다. 달러 환전부터 체결까지 2시간 걸렸다. 이제 주주가 됐다는 게 실감난다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 4, "day": 7,
                "subject": "폭락장 버팀 기록",
                "content": "오늘 보유 종목이 -8% 급락했다. 손 안 댔다. 장기 투자 원칙을 지킨 날. 멘탈 관리가 제일 어렵다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 19,
                "subject": "순자산 1천만원 달성",
                "content": "자산 집계를 해보니 처음으로 순자산 1000만원을 넘었다. 작은 숫자지만 시작이 중요하다."
            },
        ]
    },
    {
        "account": {
            "name": "한지민", "email": "jimin.han@test.com",
            "password": "Test1234!", "phone": "010-1001-0010", "gender": "female"
        },
        "memos": [
            # ── 이벤트
            {
                "memotype": "event", "year": 2026, "month": 1, "day": 25,
                "subject": "JLPT N2 시험",
                "content": "시험 장소: 서울 외국어대학교. 수험번호 확인 완료. 전날 숙면 필수. 연필 2자루 지참."
            },
            {
                "memotype": "event", "year": 2026, "month": 3, "day": 3,
                "subject": "원어민 영어 스피킹 수업 시작",
                "content": "소그룹 회화 4명 정원. 매주 화목 오전 10시. 첫 날 자기소개 준비. 교재 미리 수령."
            },
            {
                "memotype": "event", "year": 2026, "month": 5, "day": 6,
                "subject": "문화센터 스페인어 입문반 등록",
                "content": "주 1회 2시간 수업. 남미 여행 준비 목적. 교재 구매 필요. 수강료 납부 완료."
            },
            # ── 할일
            {
                "memotype": "todo", "year": 2026, "month": 1, "day": 5,
                "subject": "JLPT N2 단어장 제작",
                "content": "필수 어휘 1000개 직접 단어장 제작. 예문 포함. 매일 30개씩 암기 루틴 수립."
            },
            {
                "memotype": "todo", "year": 2026, "month": 2, "day": 19,
                "subject": "영어 학습 팟캐스트 목록 정리",
                "content": "BBC Learning English, All Ears English 구독. 출퇴근 시간 청취 계획. 주 5일 30분."
            },
            {
                "memotype": "todo", "year": 2026, "month": 4, "day": 3,
                "subject": "일본어 언어 교환 파트너 구인",
                "content": "한국어-일본어 교환 파트너 구인 게시판 등록. 주 1회 화상 통화 형식. 프로필 영어로 작성."
            },
            # ── 일기
            {
                "memotype": "diary", "year": 2026, "month": 1, "day": 25,
                "subject": "JLPT N2 시험 후기",
                "content": "독해가 예상보다 어려웠다. 청해는 무난. 합격 기준선은 넘은 것 같다. 결과는 3월에 나온다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 3, "day": 10,
                "subject": "일본어로 꿈을 꿨다",
                "content": "꿈 속에서 일본어로 대화를 나눴다. 언어가 무의식까지 스며든 것 같아 신기하고 뿌듯하다."
            },
            {
                "memotype": "diary", "year": 2026, "month": 5, "day": 14,
                "subject": "외국어로 길 안내한 날",
                "content": "외국인 관광객에게 일본어로 길 안내를 해줬다. 언어로 연결되는 순간이 이래서 좋다."
            },
        ]
    },
]


# ── API 호출 ─────────────────────────────────────────────────────────────────

def check_server():
    try:
        res = requests.get(f"{BASE_URL}/", timeout=3)
        return res.status_code == 200
    except requests.exceptions.ConnectionError:
        return False


def create_account(data: dict) -> dict:
    res = requests.post(f"{BASE_URL}/account", json=data, timeout=5)
    res.raise_for_status()
    return res.json()


def create_memo(user_id: int, data: dict) -> dict:
    res = requests.post(f"{BASE_URL}/memo/user/{user_id}", json=data, timeout=5)
    res.raise_for_status()
    return res.json()


# ── 실행 ─────────────────────────────────────────────────────────────────────

def main():
    print("=" * 55)
    print("  MYMO 테스트 데이터 생성")
    print("=" * 55)

    if not check_server():
        print(f"\n[ERROR] 서버에 연결할 수 없습니다: {BASE_URL}")
        print("  uvicorn main:app --reload 로 서버를 먼저 실행해주세요.")
        sys.exit(1)

    print(f"  서버 연결 확인: {BASE_URL}\n")

    total_accounts = 0
    total_memos    = 0
    TYPE_ICON = {"event": "📅", "todo": "✅", "diary": "📓"}

    for i, item in enumerate(TEST_DATA, 1):
        acct  = item["account"]
        memos = item["memos"]

        print(f"[{i:02d}/10] {acct['name']} ({acct['email']})")

        try:
            res     = create_account(acct)
            user_id = res["account"]["id"]
            total_accounts += 1
            print(f"         계정 생성 완료  (ID: {user_id})")
        except requests.exceptions.HTTPError as e:
            detail = e.response.json().get("detail", str(e))
            print(f"         계정 생성 실패: {detail}")
            continue

        memo_ok  = 0
        memo_err = 0
        for memo in memos:
            try:
                create_memo(user_id, memo)
                icon = TYPE_ICON.get(memo["memotype"], "•")
                print(f"         {icon} [{memo['memotype']:5}] {memo['subject']}")
                memo_ok    += 1
                total_memos += 1
            except requests.exceptions.HTTPError as e:
                detail = e.response.json().get("detail", str(e))
                print(f"         메모 생성 실패: {detail}")
                memo_err += 1

        status = f"{memo_ok}개 성공" + (f", {memo_err}개 실패" if memo_err else "")
        print(f"         메모 {status}\n")

    print("=" * 55)
    print(f"  완료: 계정 {total_accounts}개, 메모 {total_memos}개 생성")
    print("=" * 55)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        ok = check_server()
        print(f"서버 상태: {'연결됨' if ok else '연결 불가'} ({BASE_URL})")
        sys.exit(0 if ok else 1)

    main()
