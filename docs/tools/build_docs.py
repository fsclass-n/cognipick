"""프로젝트 진행일지 5종 + 산출물 5종 작성 → 한글(HWP COM)로 HWPX 저장 · PDF 변환 · 검수

    python docs/tools/build_docs.py            # 작성 + 저장 + PDF + 검수
    python docs/tools/build_docs.py --verify   # 검수만

- 실행: pywin32 · PyMuPDF 가 설치된 Python (한글 2020 이상 필요, 이 저장소는 .venv 사용)
- 진행일지: docs/tools/templates/ 의 원본 빈 양식에서 출발해 빈 셀만 채움 → 기간 · 조 · 보고자 등 메타데이터와 표 양식은 원본 그대로
- 산출물: hwpx_writer 로 표준 디자인(맑은 고딕, 짙은 녹색 표 제목 행, 셀 여백, 표-제목 간격)을 적용해 직접 생성
- PDF: docs/pdf/ 에 원본과 같은 파일 이름으로 저장
- 근거: 저장소 코드 · 설정 파일 · pytest 결과 · git 이력 (확인되지 않은 수치 · 결과는 쓰지 않음)
"""

from __future__ import annotations

import html
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hwpx_writer import Document  # noqa: E402

DOCS = Path(__file__).resolve().parents[1]
TEMPLATES = DOCS / "tools" / "templates"
OUT_DIR = DOCS / "산출물"
PDF_DIR = DOCS / "pdf"

TEAM = "김모란(조장) · 박미금 · 이오리 · 홍기흥"
TOPIC = "cognipick — AI 기반 지능형 학습 플랫폼 & 기업 수요 분석 비즈니스 플랫폼"
COURSE = "[K-Digital] 심화_생성형 AI와 AWS 클라우드를 활용한 풀스택 & 자동화 실무 개발 Final-Project"
REPO = "https://github.com/fsclass-n/cognipick"
SERVICE = "https://cognipick.onrender.com (API 문서: https://cognipick-api.onrender.com/docs)"
PORTFOLIO = "https://fsclass-n.github.io/cognipick/"

# ============================================================================ 1. 진행일지 (행 번호 → 줄 목록)
# 행: 1 주제 · 2 팀원 · 3 수행과제 · 4 도달목표 · 5 지시사항 · 6 수행사항 · 7 미수행사항 · 8 수행결과
#     9 마감회의 · 10 문제점 · 11 미해결 사항 및 과제 · 12 차기 주제   (0 기간 · 13 보고자 는 원본 유지)
# 상태 표기: [완료] [이월] [보류] [향후 과제] [해결: n단계] [미해결]
COMMON = {1: [TOPIC], 2: [TEAM]}
JOURNAL = {
    "프로젝트_진행일지_1단계_기획분석.hwpx": {
        3: ["주제 선정 및 문제 정의, 서비스 콘셉트 · 핵심 가치 확정, 요구사항(기능 · 비기능) 도출, 분석 대상 데이터 · 역량 체계 정의, 기술 스택 · 배포 구조 선정, 팀 역할 분담, 산출물 작성 방식 결정"],
        4: ["- 핵심 가치 확정: 기업이 실제로 요구하는 역량을 데이터로 도출하고, 학습자의 AI 역량 진단 결과와 맞붙여 '지금 먼저 배워야 할 강의'를 골라주는 학습 플랫폼",
            "- MVP 범위(사용자 4역할, 강의 탐색 · 수강, 수요 분석 대시보드, AI 진단 · 추천 · 튜터, 관리자 운영)와 저장소 · 개발 환경 준비"],
        5: ["- 생성형 AI(LLM)와 데이터 분석을 핵심 기능으로 포함하고 클라우드 배포까지 수행",
            "- 반응형 UI, 소셜 로그인(OAuth), 관리자 페이지, 테스트 계정, 읽기 전용 관리자 요구사항 반영",
            "- 단계별 진행일지 · 산출물 작성"],
        6: ["[완료] 주제 확정: 'cognipick' (Cognition + Pick) — 기업 수요 분석 + AI 역량 진단 + 맞춤 학습 추천을 하나의 여정으로 연결",
            "[완료] 문제 정의: 학습자는 기업이 원하는 역량을 모른 채 강의를 고름 / 기업은 채용 요건이 교육 과정 설계로 이어지지 않음 / 공고 텍스트는 비정형이라 수요 분석이 어려움",
            "[완료] 해결 방향: 공고 · 수요 데이터를 역량 단위로 구조화(시드 + AI 구조화), 진단 점수와 요구 수준의 갭(Gap)을 계산해 학습 로드맵으로 추천",
            "[완료] 권한 4역할 정의: learner(학습자) / company(기업 담당자) / admin(관리자, 보안 키 로그인) / admin_readonly(테스트 관리자, 읽기 전용)",
            "[완료] 기술 스택 선정: React(Vite) + Tailwind v4 / FastAPI + SQLAlchemy / SQLite·TiDB / Gemini API / Render + Netlify + GitHub Actions",
            "[완료] 도메인 · 저장소 확정: cognipick.onrender.com(프런트) · cognipick-api.onrender.com(API) · cognipick.netlify.app(데모) · fsclass-n/cognipick"],
        7: ["[보류] 실제 채용공고 크롤러 — 수요 데이터는 공공 데이터 분포를 모사한 시드로 시작하고 실수집 파이프라인은 향후 과제로 결정",
            "[향후 과제] 추천 · 진단 정확도 정량 평가셋 구축"],
        8: ["[완료] 요구사항 정의(기능 FR-01~13, 비기능 NFR-01~06), 역량 · 데이터 체계 정의, 기술 스택 · 배포 구조 · 일정 · 역할 분담 정리(산출물 01)",
            "[완료] 결정 사항: 소셜 로그인은 Google · Naver · Kakao 실제 OAuth 연동으로 구현, 관리자 키는 백엔드 .env 에서만 검증"],
        9: ["- AI 결과를 그대로 신뢰하지 않고 API 키가 없어도 동작하는 규칙 기반 폴백을 기본 설계에 포함하기로 합의",
            "- 공개 테스트 관리자 계정은 조회만 가능한 읽기 전용으로 분리해 보안 문제를 원천 차단하기로 합의"],
        10: ["- 공고 원문을 수집하지 않는 현 단계에서 수요 수치의 실데이터 대표성 부족 — 시드 데이터임을 문서 · 발표에 명시 필요",
             "- LLM 호출 실패 · 키 미설정 시 진단 · 추천 · 튜터가 멈출 위험",
             "- 테스트 관리자에게 쓰기 권한이 있으면 공개 계정으로 데이터 훼손 가능"],
        11: ["[해결: 2단계] Gemini 미설정 시 문제은행 · 규칙 기반으로 동작하는 폴백 설계",
             "[해결: 2단계] admin_readonly 의 쓰기 요청을 서버 미들웨어에서 403 으로 차단하는 구조 설계"],
        12: ["설계 단계 — 시스템 아키텍처, 데이터 모델 · API 명세, AI(진단 · 추천 · 튜터) 설계, 권한 · 보안, 화면, 배포 구조 설계"],
    },
    "프로젝트_진행일지_2단계_설계.hwpx": {
        3: ["시스템 아키텍처, 데이터 모델(테이블 · 관계) · API 명세, AI 기능(진단 · 추천 · 튜터 · 수요 구조화) 설계, 권한 · 보안 설계, 화면 구조 · 디자인 토큰, 배포 · CI/CD 구조 설계"],
        4: ["- 프런트엔드 · 백엔드 · 배포 파이프라인을 나눈 구조와, 라우터 · 서비스 · 모델이 분리된 백엔드 구조 확정",
            "- Gemini 와 규칙 기반이 같은 입출력 계약을 공유하는 AI 설계(키 유무와 무관하게 동일 API) 확정"],
        5: ["- 설계 근거와 트레이드오프를 함께 기록",
            "- 비밀 값은 .env 하나로 관리하고 저장소에 포함하지 않으며, VITE_ 접두사 변수에는 비밀 값을 넣지 않음"],
        6: ["[완료] 아키텍처: React SPA(Static Site) ↔ FastAPI(Docker Web Service) ↔ SQLite/TiDB, 외부 연동 Gemini REST · OAuth 3사 · Render API",
            "[완료] 데이터 모델: users 1:N enrollments · diagnoses · demand_posts, skills / courses(N:M 연결: course.skills JSON), demand_stats(월×직무×산업×지역×역량), notices, daily_metrics 설계",
            "[완료] API 명세: auth(가입 · 로그인 · test-login · admin-login · OAuth start/callback) · content(강의 · 수강 · 진도 · 나의 학습 · 역량 · 공지) · demand(overview · posts) · learn(diagnosis · recommend · tutor) · admin(회원 · 강의 · 역량 · 공지 · monitoring) 5개 라우터",
            "[완료] AI 설계: 진단 문항 생성(Gemini → 문제은행 폴백), 갭 분석(demand 요구수준 - 진단 점수), 로드맵 스코어링(갭 커버리지 × 난이도 보정), 튜터(SSE 스트리밍, 강의 코퍼스 토큰 검색 → sources), 수요 게시글 구조화",
            "[완료] 보안 설계: JWT(HS256) + PBKDF2-SHA256 해시, require_admin / require_admin_read / require_company 의존성, read_only_guard 미들웨어(admin_readonly 비-GET 403, /api/auth/* · /api/tutor/* 제외)",
            "[완료] 화면 설계: MainLayout(헤더 · GNB · 드로어 · 푸터 · Top 버튼) + AuthLayout(Split), 페이지 14종, 디자인 토큰 · SVG 차트",
            "[완료] 배포 설계: 저장소 루트 Dockerfile(백엔드) · frontend/Dockerfile(nginx) · GitHub Actions(paths-filter → 검증 → Render REST API, Deploy Hook 미사용) · netlify.toml(frontend 변경 시만 빌드)"],
        7: ["[보류] RPA · 크롤러 작업 큐 — 범위 외",
            "[향후 과제] DB 마이그레이션 도구(Alembic) — create_all + 기동 시 컬럼 보강으로 시작"],
        8: ["[완료] 아키텍처 · 데이터 흐름, 테이블 · API 명세 · 오류 규칙, AI 기능별 처리 흐름 · 폴백, 권한 · 보안, 화면 · 디자인 토큰, 배포 · CI/CD 설계(산출물 02)"],
        9: ["- 로컬 · 테스트는 SQLite, 운영은 TiDB 를 DATABASE_URL 하나로 바꿔 같은 코드를 실행하기로 결정",
            "- DATABASE_URL 이 플레이스홀더 · 비어 있으면 SQLite 로 폴백해 배포 실패를 예방하기로 결정",
            "- Deploy Hook URL 대신 Render REST API + RENDER_API_KEY 시크릿 하나로 배포하기로 결정(훅 URL 유출 · 관리 비용 제거)"],
        10: ["- Render 의 서비스 Root Directory 가 저장소 구조와 어긋나면 Dockerfile 을 못 찾아 빌드가 실패할 수 있음 → 배포 스크립트에서 API 로 자동 교정 설계",
             "- 진단 문항을 매번 LLM 에 생성시키면 비용 · 지연 발생 → 직무별 문제은행 폴백과 캐시 가능한 구조 필요",
             "- 모니터링 지표는 운영 데이터가 쌓여야 의미가 있음 → 시드 일별 지표로 화면을 먼저 검증"],
        11: ["[해결: 3단계] render-deploy.sh 에 서비스 조회 · rootDir 교정 · 배포 완료(live) 대기 로직 구현",
             "[해결: 3단계] JOBS 별 QUESTIONS 문제은행 + Gemini 생성 경로 구현"],
        12: ["구현 단계 — 백엔드 API · 인증 · OAuth · 읽기 전용 가드, AI 서비스, 프런트엔드 화면, 시드 데이터, 자동 테스트"],
    },
    "프로젝트_진행일지_3단계_구현.hwpx": {
        3: ["백엔드(FastAPI) API · 인증 · OAuth · 권한 가드, AI 서비스(진단 · 추천 · 튜터 · 구조화), 수요 분석 집계, 프런트엔드(React) 전 페이지 · 관리자, 시드 데이터, 자동 테스트(pytest)"],
        4: ["- 가입/로그인 → 강의 탐색/수강 → 수요 분석 조회 → AI 진단 → 맞춤 추천 → 튜터 질의까지 전 여정 동작",
            "- 4역할 권한 분리와 읽기 전용 관리자 차단이 서버에서 강제되고, pytest 로 핵심 규칙 회귀 방지"],
        5: ["- 설계서의 API · 권한 정책을 그대로 구현하고 변경 시 문서 갱신",
            "- 비밀번호 규칙(영문 대 · 소문자 + 숫자 + 특수문자 8자 이상)은 화면과 서버 양쪽에서 검증"],
        6: ["[완료] 백엔드: SQLAlchemy 2.x(SQLite/TiDB), JWT(HS256) · PBKDF2 해시, OAuth 3사(start/callback · state 검증), admin-login(ADMIN_SECRET_KEY) · test-login(ENABLE_TEST_LOGIN), read_only_guard 미들웨어",
            "[완료] API: content(강의 검색 · 필터 · 정렬, 상세, 수강신청 · 진도, me/learning, skills, notices), demand(overview: 월별 시리즈 · top_skills · wordcloud · 급상승 · 인사이트, posts: 기업 담당자 등록 → AI 구조화), learn(diagnosis questions/submit/latest, recommend 로드맵, tutor/chat SSE), admin(users role/delete · courses · skills · notices · monitoring)",
            "[완료] AI 서비스: services/ai.py — httpx 로 Gemini REST 직접 호출(generateContent · streamGenerateContent), 키 없으면 문제은행 · 토큰 매칭 규칙 폴백",
            "[완료] 시드: 테스트 계정 3(learner/company/readonly) + 관리자, 역량 · 강의 · 월별 수요 통계(직무×산업×지역) · 공지 · 일별 지표",
            "[완료] 프런트엔드: React 19 · Vite · Tailwind v4(@utility 토큰), MainLayout/AuthLayout · ProtectedRoute, 14개 페이지, 손작성 SVG 차트(charts.jsx), FontAwesome, API 클라이언트(토큰 · 토스트 · 오류 규격)"],
        7: ["[이월: 4단계] Render 실배포 · OAuth Redirect URI · 운영 환경 변수 등록 후 E2E 점검",
            "[이월: 4단계] Gemini API 키 등록 후 실모델 응답 품질 확인"],
        8: ["[완료] pytest 9개 통과(헬스 · 비밀번호 규칙 · 관리자 키 · 읽기 전용 403 · 학습자 관리자 차단 · 수요 필터 · 기업 구조화 · 진단/추천 · 튜터 SSE)",
            "[완료] 프런트 npm run build 성공, 주요 페이지 라우팅 · 권한 가드 확인",
            "[완료] 구현 산출물(개발 환경 · 디렉터리 · 모듈 · 기능별 구현 · 시드 · 테스트 · 트러블슈팅) 작성(산출물 03)"],
        9: ["- API 를 바꾸면 요구사항 · 설계 문서의 명세도 함께 갱신하기로 합의",
            "- 수요 수치가 시드 데이터임을 서비스 · 문서 · 발표에서 숨기지 않기로 합의(정직 원칙)"],
        10: ["- Tailwind v4 에서 사용자 클래스를 @apply 하려면 @utility 로 정의해야 함 → index.css 토큰 정리",
             "- fixed 드로어가 backdrop-filter 부모 안에서 위치 기준이 바뀌는 문제 → 헤더에서 블러 제거",
             "- JOBS/역량 태그가 프런트(site.js)와 백엔드(catalog_data.py)에 중복 → 단일 기준을 백엔드로 두고 프런트는 표시용 상수만 유지"],
        11: ["[해결: 4단계] 운영 환경 변수(JWT · ADMIN · OAuth · GEMINI) 등록 및 실연동",
             "[해결: 4단계] Render 서비스 설정(rootDir · Dockerfile 경로)과 Actions 배포 파이프라인 실동작 확인"],
        12: ["배포 단계 — Docker 이미지, Render(API · 프런트) · Netlify 배포, GitHub Actions CI/CD 실연동, 운영 점검"],
    },
    "프로젝트_진행일지_4단계_배포.hwpx": {
        3: ["Docker 이미지 빌드, Render(백엔드 Web Service · 프런트 Static Site) 배포, Netlify 데모, GitHub Actions 자동 배포 파이프라인, 운영 환경 변수 · OAuth 등록, 운영 점검"],
        4: ["- 운영 서비스 cognipick.onrender.com · API cognipick-api.onrender.com 정상 동작",
            "- main 푸시 시 변경 영역만 검증 후 Render REST API 로 배포(Deploy Hook 미사용) 동작 확인"],
        5: ["- 비밀 값은 Render 대시보드 · GitHub Secret 에만 등록, .env.example 에는 키 이름과 등록 위치만 표기",
            "- 운영 DB 는 직접 건드리지 않고 테스트는 로컬 · CI 에서 수행"],
        6: ["[완료] 루트 Dockerfile(python:3.11-slim, uvicorn, /health 체크) · frontend/Dockerfile(node → nginx)",
            "[완료] deploy.yml(paths-filter 감지 → pytest/npm build → render-deploy.sh) · ci.yml(PR 검증)",
            "[완료] render-deploy.sh: 서비스 조회 → rootDir 자동 교정 → 배포 → live 폴링(실패 시 로그 출력)",
            "[완료] netlify.toml(frontend 변경 시만 빌드, SPA 리다이렉트) · Render Static Site Rewrite",
            "[완료] 운영 점검: /health · 로그인 · 강의 · 수요 분석 · 진단/추천 · 관리자 · 딥링크 · CORS"],
        7: ["[보류] TiDB Cloud 연결 — DATABASE_URL 만 바꾸면 되도록 준비 완료, 실연결은 선택 사항으로 유지",
            "[보류] 업로드 · 파일 스토리지 — 현 범위(학습 콘텐츠 링크 기반)에서는 불필요"],
        8: ["[완료] 운영 배포 3개 도메인(Render 프런트 · API, Netlify 데모) 동작 확인",
            "[완료] 배포 구성 · 환경 변수 · CI/CD 흐름 · 실행 방법 · 운영 점검 · 트러블슈팅 작성(산출물 04)"],
        9: ["- 운영에서만 발생한 문제는 Actions/Render 로그로 원인을 확정한 뒤 스크립트나 설정으로 재발을 막기로 합의"],
        10: ["- Render Root Directory=backend 설정으로 루트 Dockerfile 을 못 찾아 빌드 실패 → 스크립트가 rootDir 자동 교정",
             "- DATABASE_URL 플레이스홀더 → 빈 값 감지해 SQLite 로 폴백",
             "- SPA 하위 경로 새로고침 404 → Rewrite / nginx try_files 로 해결",
             "- 무료 플랜 유휴 슬립 첫 요청 지연 — 시연 전 /health 예열"],
        11: ["[해결: 5단계] UI 전면 개편(Pick Signal → Pebble)과 읽기 전용 관리자 표시를 운영에 반영",
             "[미해결] TiDB 실연결, 실수집 크롤러 — 향후 과제로 유지"],
        12: ["피드백 단계 — UI/UX 개편 반영, 권한 · 안내 문구 정비, 발표자료 · 문서 · PDF 정리"],
    },
    "프로젝트_진행일지_5단계_피드백.hwpx": {
        3: ["UI/UX 전면 개편(Pick Signal 디자인 토큰 · Pebble 시그니처 · 실사 이미지), 권한 · 읽기 전용 안내 정비, 발표자료 제작 · 발표 대본, 화면 캡처 · 문서 정리, 진행일지 · 산출물 작성 및 PDF 변환"],
        4: ["- 상용 EdTech 수준의 브랜드 · 레이아웃 · 반응형 완성도 확보",
            "- 발표자료(16장) · 발표 대본 · 진행일지 · 산출물 · PDF 완성"],
        5: ["- 실제로 구현 · 검증되지 않은 수치(수요 건수, 정확도)는 화면 · 문서에 실데이터처럼 넣지 않고 시드임을 명시",
            "- 권한은 화면이 아닌 서버 미들웨어에서 강제"],
        6: ["[완료] 디자인 개편: Pick Signal 토큰(electric indigo + signal mint), Sora + Pretendard 폰트, Pebble 시그니처 형태(로고 · 파비콘 · 사진 프레임), RingMark 워터마크",
            "[완료] 실사 이미지: Unsplash License 사진을 로컬 WebP 로 최적화해 배치, 출처를 src/lib/photos.js · /info/data-sources 에 표기(핫링크 금지)",
            "[완료] 소셜 로그인 버튼을 Kakao/Naver/Google 브랜드 가이드에 맞게 제작(SocialButtons.jsx)",
            "[완료] 발표자료: tools/build_presentation.py → docs/cognipick_발표자료.pptx(16장, Skill Metro 진행선, 발표자 노트에 대본) + docs/presentation.md, 화면 캡처는 Playwright 로 실제 앱에서 촬영(docs/assets)",
            "[완료] 진행일지 · 산출물 표준 디자인 작성 및 docs/pdf PDF 변환 · 자동 검수"],
        7: ["[향후 과제] 실제 채용공고 수집 파이프라인 · 추천 정확도 정량 평가 · TiDB 연결"],
        8: ["[완료] pytest 9개 · npm build 통과 유지, 개편 후 주요 화면 캡처 점검",
            "[완료] 피드백 반영 내역 · 요구사항 충족 점검 · 운영 방법 · 회고 · 향후 계획 작성(산출물 05)"],
        9: ["- 회고: 폴백(문제은행 · 규칙 · SQLite)을 기본 설계에 넣어 외부 키 없이도 전 기능 시연 가능했던 것이 최대 강점",
            "- 배포 자동화는 훅 URL 보다 REST API + 단일 시크릿 방식이 설정 오류를 스크립트로 자가 교정할 수 있어 유리"],
        10: ["- 수요 수치가 시드 데이터라 실제 채용 시장과 괴리 가능 — 발표에서도 '실수집은 로드맵'으로 명시(정직 원칙)",
             "- 무료 플랜 콜드 스타트 지연(약 1분) — 시연 전 서버 예열로 운영"],
        11: ["[미해결] 실제 수집 파이프라인(크롤링 · 공공 API) 미구현 — demand_stats 는 시드",
             "[미해결] 추천 · 진단의 정량 품질 지표 없음(주관 평가 + 회귀 테스트만)",
             "[향후 과제] Alembic 마이그레이션, 알림 · 수료증, 기업 대시보드 확장"],
        12: ["고도화 — 실수집 데이터 파이프라인, 추천 정확도 평가셋, TiDB 전환, 알림 · 성취 시스템"],
    },
}


JOURNAL_CONTENT_PARA = "2"   # 원본 양식에서 내용 셀(왼쪽 정렬)이 쓰는 문단 모양


def _para_xml(text: str, para_pr: str, char_pr: str) -> str:
    return (f'<hp:p id="0" paraPrIDRef="{para_pr}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
            f'<hp:run charPrIDRef="{char_pr}"><hp:t>{html.escape(text, quote=False)}</hp:t></hp:run></hp:p>')


def fill_journal(template: Path, out: Path, rows: dict) -> None:
    """원본 빈 양식의 빈 셀에만, 그 셀의 문단 · 글자 모양 그대로 내용을 넣는다."""
    rows = {**COMMON, **rows}
    with zipfile.ZipFile(template) as z:
        items = {n: z.read(n) for n in z.namelist()}
        infos = {i.filename: i for i in z.infolist()}
    xml = items["Contents/section0.xml"].decode("utf-8")

    def repl(m):
        tc = m.group(0)
        col, row = map(int, re.search(r'<hp:cellAddr colAddr="(\d+)" rowAddr="(\d+)"', tc).groups())
        target = (row in (1, 2) and col == 2) or (3 <= row <= 12 and col == 1)
        if not target or row not in rows or re.search(r"<hp:t>[^<]+</hp:t>", tc):
            return tc
        p = re.search(r'<hp:p id="0" paraPrIDRef="(\d+)"[^>]*><hp:run charPrIDRef="(\d+)"', tc)
        body = "".join(_para_xml(t, p.group(1), p.group(2)) for t in rows[row])
        return re.sub(r"(<hp:subList[^>]*>).*?(</hp:subList>)", lambda s: s.group(1) + body + s.group(2), tc, count=1, flags=re.S)

    xml = re.sub(r"<hp:tc .*?</hp:tc>", repl, xml, flags=re.S)
    xml = xml.replace("조휘일", "김모란")
    # 표준 스타일: 셀 내부 여백 상하 2mm · 좌우 2.5mm (표 틀 · 행 · 열은 그대로)
    xml = re.sub(r'<hp:(cellMargin|inMargin) left="\d+" right="\d+" top="\d+" bottom="\d+"/>',
                 lambda m: f'<hp:{m.group(1)} left="709" right="709" top="567" bottom="567"/>', xml)
    xml = xml.replace('hasMargin="0"', 'hasMargin="1"')
    items["Contents/section0.xml"] = xml.encode("utf-8")
    # 표준 스타일: 셀 본문 문단(왼쪽 정렬) 줄 간격 130%(원본 양식 값) · 항목 아래 1pt → 1쪽 양식 유지
    header = items["Contents/header.xml"].decode("utf-8")
    content_pp = re.search(r'<hp:cellAddr colAddr="1" rowAddr="6"', xml) and JOURNAL_CONTENT_PARA

    def tune(m):
        pp = m.group(0)
        if f'id="{content_pp}"' not in pp:
            return pp
        pp = re.sub(r'<hh:lineSpacing type="PERCENT" value="\d+"', '<hh:lineSpacing type="PERCENT" value="130"', pp)
        return re.sub(r'<hc:next value="\d+"', '<hc:next value="100"', pp)

    items["Contents/header.xml"] = re.sub(r"<hh:paraPr id=.*?</hh:paraPr>", tune, header, flags=re.S).encode("utf-8")
    with zipfile.ZipFile(out, "w") as z:
        for name, data in items.items():
            z.writestr(infos[name], data, compress_type=zipfile.ZIP_STORED if name == "mimetype" else zipfile.ZIP_DEFLATED)


# ============================================================================ 2. 산출물
BREAKS: dict[str, set] = {}   # 산출물별로 쪽 나눔이 필요한 제목 (2차 배치 검사 결과)


def new_doc(no: str, title: str, stage: str, period: str) -> Document:
    d = Document(f"cognipick  ·  {no}. {title}", frozenset(BREAKS.get(no, ())))
    d.title(f"{no}. {title}", TOPIC)
    d.meta([["프로젝트", TOPIC], ["과정", COURSE], ["단계", stage], ["기간", period],
            ["작성", f"3조 · {TEAM}"], ["서비스", SERVICE], ["저장소", REPO]])
    return d


def output_01() -> Document:
    d = new_doc("01", "기획·분석 산출물", "1단계 기획·분석", "2026년 11월 23일(월) ~ 11월 24일(화)")

    d.h1("1. 서비스 개요")
    d.p("**cognipick**(Cognition + Pick)은 기업 채용·직무 데이터를 분석해 '기업이 실제로 요구하는 역량'을 도출하고, "
        "학습자의 AI 역량 진단 결과와 맞붙여 **맞춤형 학습 경로와 콘텐츠를 골라(Pick) 추천**하는 B2B/B2C 지능형 학습 플랫폼이다. "
        "수요 분석 → 역량 진단 → 맞춤 추천 → 학습 수강 → AI 튜터 → 운영 관리까지 학습의 전 과정을 하나의 서비스로 연결한다.")
    d.bullets([
        "서비스명: cognipick / 팀: 3조 4인(김모란(조장) · 박미금 · 이오리 · 홍기흥)",
        "핵심 가치: '무엇을 배울까'의 답을 감이 아니라 기업 수요 데이터와 내 역량 갭(Gap)으로 제시",
        "대상: 역량을 키우려는 학습자(B2C), 채용 요건을 교육 과정으로 연결하려는 기업 담당자(B2B), 운영 관리자",
    ])

    d.h1("2. 문제 정의 및 배경")
    d.table(["#", "문제", "해결 방향"], [
        ["P1", "학습자는 기업이 실제로 요구하는 역량을 모른 채 강의를 고른다", "기업 수요 데이터를 역량 단위로 구조화해 '요구 역량 TOP · 급상승 역량'을 공개"],
        ["P2", "채용공고·직무 요건은 비정형 텍스트라 수요 분석과 교육 과정 설계로 이어지지 않는다", "Gemini 구조화 + 규칙 기반으로 직무·역량·수준을 정형화"],
        ["P3", "자기 역량 수준을 객관적으로 알기 어려워 무엇부터 공부할지 판단이 어렵다", "AI 역량 진단(직무별 문항) → 점수와 요구 수준의 갭 산출 → 학습 로드맵 추천"],
        ["P4", "추천만 있고 학습 진행 · 운영이 끊긴다", "수강신청·진도·나의 학습·AI 튜터·관리자 모니터링까지 한 서비스에 통합"],
    ], widths=[7, 48, 45])
    d.p("공개 테스트 관리자 계정에 실제 쓰기 권한이 있으면 누구나 데이터를 바꿀 수 있으므로, 관리자 화면은 그대로 보여 주되 변경은 "
        "서버에서 차단하는 **읽기 전용 관리자(admin_readonly)** 역할을 기획 단계부터 포함했다.")

    d.h1("3. 서비스 목표 및 범위")
    d.h2("3.1 목표")
    d.bullets([
        "직무·산업·지역 조건으로 기업 요구 역량을 조회하는 수요 분석 대시보드 제공",
        "직무별 AI 역량 진단과 '기업 수요 대비 갭' 분석, 갭을 메우는 단계별 학습 로드맵(Pick) 추천",
        "강의 탐색·수강·진도·나의 학습 현황과 학습 콘텐츠 기반 AI 튜터(SSE 스트리밍) 제공",
        "기업 담당자가 수요를 등록하면 AI가 역량·수준으로 구조화해 반영",
        "관리자 운영(회원·콘텐츠·역량·공지·모니터링) + 읽기 전용 테스트 관리자",
    ])
    d.h2("3.2 범위(MVP)와 제외")
    d.table(["구분", "내용"], [
        ["포함", "인증(이메일+JWT, OAuth 3사, 테스트/관리자 로그인) · 강의 탐색/상세/수강/진도 · 수요 분석 대시보드 · 수요 등록·AI 구조화 · AI 진단/추천/튜터 · 관리자 CRUD/모니터링 · 읽기 전용 관리자 · Render/Netlify/Actions 자동 배포"],
        ["제외(향후)", "실제 채용공고 크롤링·공공 API 수집 파이프라인(현재는 시드 데이터), 결제, 알림·수료증, 모바일 앱"],
        ["정직 원칙", "수요 수치는 공공 데이터 분포를 모사한 시드 데이터다. 서비스·문서·발표에 시드임을 명시하고 실데이터처럼 표현하지 않는다"],
    ], widths=[18, 82])

    d.h1("4. 사용자 정의 및 권한")
    d.table(["역할", "대상", "권한", "진입 방법"], [
        ["learner", "학습자", "강의 탐색·수강·진도, 진단·추천·튜터, 나의 학습", "회원가입 / 테스트 로그인"],
        ["company", "기업 담당자", "learner 기능 + 수요 게시글 등록·조회(AI 구조화)", "회원가입(role 선택) / 테스트 로그인"],
        ["admin", "실제 관리자", "전체 CRUD: 회원 권한·삭제, 강의·역량·공지 관리, 모니터링", "관리자 로그인(ADMIN_SECRET_KEY, 서버 검증)"],
        ["admin_readonly", "테스트 관리자", "관리자 화면 조회 전부, 변경 요청은 서버에서 403 차단", "테스트 관리자 로그인"],
    ], widths=[16, 14, 48, 22])
    d.caption("admin_readonly 차단은 미들웨어(read_only_guard)에서 비-GET /api/* 요청을 일괄 403 처리. 예외: /api/auth/*(로그인 계열), /api/tutor/*(조회형 대화)")

    d.h1("5. 요구사항 정의")
    d.h2("5.1 기능 요구사항")
    d.table(["ID", "요구사항", "우선"], [
        ["FR-01", "이메일 회원가입(비밀번호: 영문 대소·숫자·특수문자 8자+) · 로그인(JWT)", "상"],
        ["FR-02", "소셜 로그인 OAuth 2.0(Google · Naver · Kakao) start/callback", "상"],
        ["FR-03", "테스트 계정 간편 로그인(학습자/기업/테스트 관리자) · 관리자 키 로그인", "상"],
        ["FR-04", "강의 목록 검색 · 필터(난이도 · 역량) · 정렬, 강의 상세(커리큘럼 · 역량 태그)", "상"],
        ["FR-05", "수강신청 · 진도 갱신 · 나의 학습 현황(진도율)", "상"],
        ["FR-06", "기업 수요 분석 overview(직무·산업·지역 필터, 월별 트렌드, TOP 역량, 워드클라우드, 인사이트)", "상"],
        ["FR-07", "기업 담당자 수요 등록 → AI가 직무·역량·수준으로 구조화", "중"],
        ["FR-08", "AI 역량 진단: 직무별 문항 생성(Gemini/문제은행) · 제출 → 점수·갭·준비도", "상"],
        ["FR-09", "맞춤 학습 추천(Pick): 갭 분석 기반 추천 강의 · 단계별 로드맵 · 예상 기간", "상"],
        ["FR-10", "AI 튜터: 학습 콘텐츠 기반 질의응답, SSE 스트리밍, 근거 강의(sources) 표기", "중"],
        ["FR-11", "관리자: 회원 권한 변경·삭제, 강의·역량·공지 CRUD, 모니터링 대시보드", "상"],
        ["FR-12", "공지사항 목록(고정 공지 우선)", "중"],
        ["FR-13", "공통 레이아웃(헤더 GNB·모바일 드로어·푸터·Top 버튼), 반응형, 스켈레톤/빈 상태", "상"],
    ], widths=[10, 80, 10])
    d.h2("5.2 비기능 요구사항")
    d.table(["ID", "요구사항"], [
        ["NFR-01", "외부 키(Gemini · OAuth)가 없어도 전 기능 동작 — 규칙 기반 폴백 기본 설계"],
        ["NFR-02", "권한은 서버에서 강제(의존성 가드 + 미들웨어). 프런트 비활성화는 보조 수단"],
        ["NFR-03", "비밀 값은 .env 단일 관리 · 저장소 비포함 · VITE_ 변수에 비밀 값 금지"],
        ["NFR-04", "main 푸시 시 변경 영역만 검증·배포, 배포 후 5분 내 반영 목표"],
        ["NFR-05", "데스크톱 4열 / 태블릿 2열 / 모바일 1열 카드 그리드, 390px 이상 반응형"],
        ["NFR-06", "핵심 규칙(권한 · 읽기 전용 · 수요 필터 · 진단/추천 · 튜터)은 pytest 회귀 테스트로 보호"],
    ], widths=[12, 88])

    d.h1("6. 분석 대상 데이터 · 역량 체계")
    d.bullets([
        "수요 통계 demand_stats: 월 × 직무 × 산업 × 지역 × 역량의 공고 건수(시드 — 공공 고용 데이터 분포 모사)",
        "수요 게시글 demand_posts: 기업 담당자가 입력한 직무·요구사항 → AI 구조화(역량 목록 · 수준)",
        "역량 마스터 skills: 카테고리별 역량 태그(LLM/프롬프트, MLOps, Kubernetes, FastAPI, TypeScript 등)",
        "강의 courses: 난이도(입문/중급/심화) · 학습시간 · 커리큘럼 · 연관 역량 태그",
        "직무 체계 JOBS: 데이터 분석가 · AI/ML 엔지니어 · 백엔드 개발자 · 프런트엔드 개발자 · 클라우드/DevOps · 데이터 엔지니어",
    ])

    d.h1("7. 기술 스택 및 배포 환경")
    d.table(["영역", "선정", "선정 근거"], [
        ["Frontend", "React 19 + Vite + Tailwind CSS v4 + React Router", "SPA·컴포넌트 재사용, Tailwind v4 @utility 디자인 토큰, 빠른 빌드"],
        ["Backend", "Python 3.11 + FastAPI + SQLAlchemy 2.x + PyJWT + httpx", "비동기·자동 문서(/docs), 타입 검증, 의존성 주입으로 권한 강제"],
        ["DB", "SQLite(기본) / TiDB(mysql+pymysql, DB_SSL)", "DATABASE_URL 하나로 전환, 개발·테스트는 무설정"],
        ["AI", "Google Gemini REST(generateContent · streamGenerateContent)", "구조화 출력·스트리밍, 키 없으면 규칙 폴백"],
        ["차트", "직접 구현한 SVG(charts.jsx)", "외부 차트 라이브러리 없이 번들 경량화"],
        ["배포", "Render(Web Service·Static Site) + Netlify(데모) + GitHub Actions", "Docker 지원, 무료 플랜, push 자동 배포(REST API 방식)"],
        ["폰트·아이콘", "Sora(제목) + Pretendard(본문) + FontAwesome", "상용 EdTech 수준 타이포 · 아이콘 일관성"],
    ], widths=[13, 47, 40])
    d.table(["구분", "URL"], [
        ["GitHub Repository", REPO], ["GitHub Pages", PORTFOLIO],
        ["Frontend (Netlify 데모)", "https://cognipick.netlify.app"],
        ["Frontend (Render)", "https://cognipick.onrender.com"],
        ["Backend API (Render)", "https://cognipick-api.onrender.com (헬스: /health, 문서: /docs)"],
    ], widths=[28, 72])

    d.h1("8. 개발 일정(WBS) 및 역할 분담")
    d.table(["단계", "기간", "주요 산출"], [
        ["1단계 기획·분석", "11/23 ~ 11/24", "요구사항 정의 · 역량 체계 · 기술 선정 · 산출물 01"],
        ["2단계 설계", "11/25 ~ 11/27", "아키텍처 · 데이터 모델 · API/AI/권한/화면/배포 설계 · 산출물 02"],
        ["3단계 구현", "11/30 ~ 12/09", "백엔드 · 프런트 · AI · 시드 · 테스트 · 산출물 03"],
        ["4단계 배포", "12/10 ~ 12/17", "Docker · Render · Netlify · CI/CD · 운영 점검 · 산출물 04"],
        ["5단계 피드백", "12/18 ~ 12/21", "UI 개편 반영 · 발표자료 · 문서·PDF · 산출물 05"],
    ], widths=[22, 22, 56])
    d.table(["이름", "역할", "주요 담당"], [
        ["김모란 (조장)", "PM · 백엔드", "총괄 · 일정, FastAPI 구조 · 인증/권한 · API, DB 설계 · 연동, 발표"],
        ["박미금", "프런트엔드 · UI/UX", "화면 설계 · 디자인 토큰, React + Tailwind 구현, 레이아웃 · 반응형"],
        ["이오리", "데이터 수집 · 분석", "수요 데이터 체계 · 시드/집계, 통계 · 모니터링 지표, 분석 근거 정리"],
        ["홍기흥", "AI · 인프라", "Gemini 연동 · 폴백 · 프롬프트, 추천/튜터 로직, Docker · CI/CD · 배포"],
    ], widths=[16, 20, 64])

    d.h1("9. 위험 요소 및 검토 사항")
    d.table(["위험", "영향", "대응"], [
        ["수요 수치가 시드 데이터", "실데이터 대표성 부족", "시드임을 명시(정직 원칙), 실수집 파이프라인을 로드맵으로"],
        ["Gemini 키 미설정·호출 실패", "AI 기능 중단 위험", "문제은행·규칙·토큰 매칭 폴백으로 기능 자체는 유지"],
        ["공개 테스트 관리자의 쓰기", "데이터 훼손", "admin_readonly 분리 + 서버 미들웨어 403"],
        ["무료 플랜 콜드 스타트", "첫 요청 지연", "시연 전 /health 예열, 문서에 운영 방법 명시"],
    ], widths=[28, 24, 48])
    return d


def output_02() -> Document:
    d = new_doc("02", "설계 산출물", "2단계 설계", "2026년 11월 25일(수) ~ 11월 27일(금)")

    d.h1("1. 시스템 아키텍처")
    d.p("React SPA(정적 호스팅) ↔ FastAPI(Docker Web Service) ↔ DB(SQLite/TiDB) 3계층 구조. "
        "외부 연동은 Gemini API, OAuth 3사, Render REST API 세 곳뿐이며 모두 백엔드·배포 파이프라인에서만 비밀 값을 쓴다.")
    d.table(["계층", "구성", "역할"], [
        ["Client", "React 19 + Vite + Tailwind v4 (Render Static Site / Netlify)", "화면 · 라우팅 · 권한 가드(보조), API 호출(fetch + Bearer JWT)"],
        ["API", "FastAPI (backend.app) — routers 5종 · services · models", "인증·권한 강제, 수요 집계, 진단/추천/튜터, 관리자"],
        ["AI", "services/ai.py → Gemini REST 또는 규칙 폴백", "문항 생성 · 구조화 · 추천 문장 · 튜터 응답 스트리밍"],
        ["Data", "SQLAlchemy → SQLite(기본) / TiDB(DATABASE_URL)", "9개 테이블, 기동 시 create_all + 시드"],
        ["배포", "GitHub Actions → Render REST API · Netlify Git 연동", "변경 영역 감지 → 검증 → 배포(Deploy Hook 미사용)"],
    ], widths=[11, 51, 38])
    d.caption("트레이드오프: Render 무료 플랜은 유휴 슬립이 있으나 비용 0으로 실배포 가능 → /health 예열로 보완")

    d.h1("2. 데이터 모델 설계")
    d.table(["테이블", "주요 컬럼", "관계 · 용도"], [
        ["users", "email(uq) · name · role · provider · password_hash · target_job · is_active", "4역할(learner/company/admin/admin_readonly), OAuth provider 식별"],
        ["skills", "name(uq) · category", "역량 마스터, 강의·수요·진단이 참조하는 공통 태그"],
        ["courses", "title · instructor · level · hours · hue · skills(JSON) · curriculum(JSON) · summary", "skills 와 N:M(JSON 태그), 강의 카드·상세·추천 대상"],
        ["enrollments", "user_id → users · course_id → courses · progress · created_at", "수강신청과 진도(0~100)"],
        ["demand_stats", "month · job · industry · region · skill · count", "월×직무×산업×지역×역량 공고 건수(시드) — overview 집계 원천"],
        ["demand_posts", "user_id → users · job · industry · raw_text · skills(JSON) · levels(JSON)", "기업 담당자 수요 + AI 구조화 결과"],
        ["diagnoses", "user_id → users · job · scores(JSON) · answers(JSON) · created_at", "역량 진단 결과, 추천의 입력"],
        ["notices", "title · body · pinned · created_at", "공지사항(고정 공지 우선)"],
        ["daily_metrics", "day(uq) · active_users · collected · analysis_* · reco_* · enroll_conversions · avg_progress · completion_rate", "관리자 모니터링 일별 지표(시드)"],
    ], widths=[16, 48, 36])
    d.caption("설계 메모: 역량 태그는 별도 매핑 테이블 대신 courses.skills JSON 배열 — MVP에서 조인 비용 대신 유연성 택함")

    d.h1("3. API 명세")
    d.h2("3.1 인증 /api/auth")
    d.table(["Method", "경로", "설명", "권한"], [
        ["POST", "/register", "이메일 가입(비밀번호 규칙 검증)", "공개"],
        ["POST", "/login", "이메일 로그인 → JWT", "공개"],
        ["POST", "/test-login", "테스트 계정 간편 로그인(learner/company/readonly)", "공개(ENABLE_TEST_LOGIN)"],
        ["POST", "/admin-login", "관리자 로그인(ADMIN_SECRET_KEY)", "공개(서버 키 검증)"],
        ["GET", "/me", "내 정보", "로그인"],
        ["GET", "/providers", "활성화된 OAuth 제공자 목록", "공개"],
        ["GET", "/oauth/{provider}/start", "OAuth 시작(google/naver/kakao)", "공개"],
        ["GET", "/oauth/{provider}/callback", "OAuth 콜백 → 프런트로 토큰 전달", "공개"],
    ], widths=[10, 40, 35, 15])
    d.h2("3.2 콘텐츠 /api/content")
    d.table(["Method", "경로", "설명", "권한"], [
        ["GET", "/courses?q=&level=&skill=&sort=", "강의 목록(검색·필터·정렬)", "공개"],
        ["GET", "/courses/{id}", "강의 상세(수강 중이면 진도 포함)", "공개"],
        ["POST", "/courses/{id}/enroll", "수강신청(중복 방지)", "로그인"],
        ["PUT", "/courses/{id}/progress", "진도 갱신(0~100)", "로그인"],
        ["GET", "/me/learning", "나의 학습 현황", "로그인"],
        ["GET", "/skills · /notices", "역량 태그 · 공지사항", "공개"],
    ], widths=[10, 42, 33, 15])
    d.h2("3.3 수요 분석 /api/demand")
    d.table(["Method", "경로", "설명", "권한"], [
        ["GET", "/overview?job=&industry=&region=", "필터 옵션 · 월별 트렌드 · TOP 역량 · 워드클라우드 · KPI · 인사이트", "공개"],
        ["POST", "/posts", "수요 등록 → AI 구조화(역량·수준)", "company"],
        ["GET", "/posts", "등록한 수요 목록", "company"],
    ], widths=[10, 44, 34, 12])
    d.h2("3.4 학습 /api/learn")
    d.table(["Method", "경로", "설명", "권한"], [
        ["GET", "/diagnosis/questions?job=", "직무별 진단 문항(Gemini 생성 또는 문제은행)", "공개"],
        ["POST", "/diagnosis/submit", "답변 제출 → 점수 · 갭 · 준비도 저장", "로그인"],
        ["GET", "/diagnosis/latest?job=", "최근 진단 결과", "로그인"],
        ["GET", "/recommend?job=", "갭 분석 → 추천 강의(picks) · 단계 로드맵(stages) · 총 주수", "로그인"],
        ["POST", "/tutor/chat", "AI 튜터 질의응답, SSE 스트리밍 + 근거 강의(sources)", "공개(게스트 허용)"],
    ], widths=[10, 42, 36, 12])
    d.h2("3.5 관리자 /api/admin")
    d.table(["Method", "경로", "설명", "권한"], [
        ["GET", "/users?q=", "회원 목록", "admin 읽기(readonly 포함)"],
        ["PATCH · DELETE", "/users/{id}/role · /users/{id}", "권한 변경 · 회원 삭제", "admin"],
        ["GET · POST · PUT · DELETE", "/courses · /courses/{id}", "강의 조회 · 등록 · 수정 · 삭제", "admin"],
        ["POST · DELETE", "/skills · /skills/{id}", "역량 태그 관리", "admin"],
        ["POST · PUT · DELETE", "/notices · /notices/{id}", "공지 관리", "admin"],
        ["GET", "/monitoring", "일별 시리즈 + KPI(수집·분석 성공률·추천 CTR·전환율·활성 사용자·진도·수료율) + 총계", "admin 읽기"],
    ], widths=[18, 40, 28, 14])
    d.caption("오류 규칙: 400 입력 오류 · 401 미인증 · 403 권한/읽기 전용 · 404 없음. 프런트 ApiError 가 detail 문구를 토스트로 표시")

    d.h1("4. AI 기능 설계 (services/ai.py)")
    d.p("모든 AI 기능은 **Gemini 우선, 규칙 폴백** 이중 경로다. GEMINI_API_KEY 가 없거나 호출이 실패해도 같은 응답 형식을 돌려준다.")
    d.table(["기능", "입력 → 출력", "Gemini 경로", "폴백 경로"], [
        ["진단 문항", "직무 → 문항(역량 · 질문 · 선택지)", "generateContent 로 문항 생성", "직무별 문제은행(QUESTIONS)"],
        ["갭 분석·추천", "진단 점수 + demand 요구수준 → gaps → picks/stages", "추천 근거 문장 보강", "갭 크기×강의 역량 커버리지 점수화 → 상위 6개, 단계별 weeks"],
        ["AI 튜터", "질문 → 스트리밍 답변 + sources", "streamGenerateContent SSE", "질문 토큰↔강의 코퍼스 매칭 상위 강의 근거로 규칙 응답"],
        ["수요 구조화", "기업 게시글 raw_text → skills/levels", "구조화 출력", "키워드·역량 사전 매칭(extract_skills)"],
    ], widths=[14, 34, 26, 26])
    d.bullets([
        "갭(Gap) 계산: demand_stats 요구수준(required_levels) - 진단 점수, 갭이 큰 역량 순 정렬",
        "로드맵: 갭을 커버하는 강의에 점수(커버 갭 합)를 매겨 상위 6강을 picks, 단계(stage)로 묶어 total_weeks 산출",
        "튜터 응답은 text/event-stream(SSE)으로 스트리밍하고 참고 강의 id·제목을 sources 로 함께 전달",
    ])

    d.h1("5. 권한 · 보안 설계")
    d.table(["항목", "설계"], [
        ["비밀번호", "PBKDF2-SHA256 해시(솔트+반복), 규칙: 영문 대소·숫자·특수문자 조합 8자+ — 프런트·서버 이중 검증"],
        ["토큰", "JWT(HS256), 프런트 localStorage(cognipick.token) + Authorization Bearer"],
        ["역할 가드", "get_current_user · require_company · require_admin · require_admin_read 의존성"],
        ["읽기 전용", "read_only_guard 미들웨어: admin_readonly 토큰의 비-GET /api/* → 403 (예외 /api/auth/* · /api/tutor/*). 프런트는 readOnly 플래그로 버튼 비활성(보조)"],
        ["OAuth", "provider start → state 검증 → callback → 사용자 조회/생성 → 프런트로 토큰 전달"],
        ["CORS", "CORS_ORIGINS 에 로컬 + Netlify + Render 도메인 명시"],
        ["비밀 값", "JWT_SECRET_KEY · ADMIN_SECRET_KEY · OAuth 시크릿 · GEMINI_API_KEY 는 백엔드 .env/Render 대시보드만. VITE_ 에 비밀 금지"],
        ["DB", "DATABASE_URL 비어 있거나 플레이스홀더면 SQLite 폴백(배포 실패 방지), TiDB 는 DB_SSL=true"],
    ], widths=[15, 85])

    d.h1("6. 화면 설계")
    d.h2("6.1 레이아웃 · 라우팅")
    d.bullets([
        "MainLayout: 헤더(로고 · GNB 5개 · 로그인/마이/관리자 · 모바일 햄버거↔X 드로어) + Outlet + 푸터(팀 · 링크 · 출처) + Top 플로팅 버튼",
        "AuthLayout: Split 화면(좌 브랜드 · 우 폼) — /login /register /oauth/callback",
        "ProtectedRoute: 미로그인 → /login 리다이렉트, roles 지정 시 권한 없으면 차단(/admin 은 admin · admin_readonly)",
        "정의되지 않은 경로 → /404, 최초 진입은 /",
    ])
    d.h2("6.2 페이지")
    d.table(["경로", "페이지", "주요 UI"], [
        ["/", "Main", "히어로 · 수요 TOP 역량 · 추천 강의 · 로드맵 소개"],
        ["/courses · /courses/:id", "Courses · CourseDetail", "검색·필터 카드 그리드 · 커리큘럼·역량 태그·수강/진도"],
        ["/demand", "Demand", "직무·산업·지역 필터, 트렌드 차트 · 워드클라우드 · 인사이트"],
        ["/diagnosis", "Diagnosis", "직무 선택 → 문항 → 레이더/갭 시각화(로그인)"],
        ["/pick", "Pick", "추천 강의 · 단계별 학습 로드맵 타임라인(로그인)"],
        ["/tutor", "Tutor", "채팅 UI · 스트리밍 표시 · 근거 강의 출처"],
        ["/mypage", "MyPage", "나의 학습 현황 · 진도(로그인)"],
        ["/admin", "Admin", "회원 · 강의 · 역량 · 공지 관리 + 모니터링 대시보드"],
        ["/login · /register · /oauth/callback", "인증", "테스트 계정 버튼 · 소셜 버튼 · 비밀번호 실시간 체크"],
        ["/info/:slug · /404", "Info · NotFound", "약관·개인정보·데이터 출처 · 404"],
    ], widths=[30, 18, 52])
    d.h2("6.3 디자인 토큰 · 컴포넌트")
    d.bullets([
        "디자인 컨셉 'Pick Signal': electric indigo(brand) + signal mint(accent), Sora(제목) + Pretendard(본문)",
        "시그니처 형태: Pebble(조약돌 실루엣 — 로고·파비콘·사진 프레임), RingMark 워터마크",
        "재사용 컴포넌트는 Tailwind v4 @utility 로 정의, 차트는 손작성 SVG(charts.jsx), 아이콘은 FontAwesome 통일",
        "사진은 Unsplash License 를 로컬 WebP 로 최적화(public/images), 출처를 src/lib/photos.js · /info/data-sources 에 표기",
    ])

    d.h1("7. 배포 · CI/CD 설계")
    d.table(["구성", "방식"], [
        ["백엔드", "저장소 루트 Dockerfile(python:3.11-slim → uvicorn) → Render Web Service(Docker, 헬스 /health)"],
        ["프런트", "frontend/Dockerfile(node 빌드 → nginx) 또는 Render Static Site(npm run build → dist, Rewrite /* → /index.html)"],
        ["데모", "Netlify: netlify.toml(frontend/ 변경 시에만 빌드 ignore, SPA 리다이렉트, /assets immutable)"],
        ["CI", "ci.yml: PR·develop → pytest + npm run build"],
        ["CD", "deploy.yml: main push → dorny/paths-filter(backend/**·requirements.txt·Dockerfile → api / frontend/** → web) → 각각 pytest/npm build → render-deploy.sh"],
        ["배포 호출", "RENDER_API_KEY(GitHub Secret)로 Render REST API 호출 — 서비스 조회 → rootDir 자동 교정 → 배포 트리거 → live 폴링. Deploy Hook URL 미사용, Render Auto-Deploy Off"],
    ], widths=[12, 88])
    d.table(["환경 변수", "등록 위치", "용도"], [
        ["JWT_SECRET_KEY · ADMIN_SECRET_KEY · ADMIN_EMAIL", "Render API 대시보드", "JWT 서명 · 관리자 로그인"],
        ["DATABASE_URL · DB_SSL", "Render API 대시보드", "비우면 SQLite, TiDB 연결 시 SSL 필수"],
        ["GEMINI_API_KEY · GEMINI_MODEL", "Render API 대시보드", "Gemini 호출(없으면 폴백)"],
        ["GOOGLE/NAVER/KAKAO_CLIENT_ID · SECRET", "Render API 대시보드", "OAuth 3사"],
        ["CORS_ORIGINS · FRONTEND_URL · BACKEND_PUBLIC_URL", "Render API 대시보드", "CORS · OAuth 리다이렉트"],
        ["ENABLE_TEST_LOGIN · TEST_USER_PASSWORD", "Render API 대시보드", "테스트 로그인 계정"],
        ["VITE_API_BASE_URL", "Render Static Site · Netlify · 로컬 .env", "프런트의 API 주소"],
        ["RENDER_API_KEY (+SERVICE_ID 선택)", "GitHub Secret/Variable", "Actions → Render 배포"],
    ], widths=[45, 27, 28])
    return d


def output_03() -> Document:
    d = new_doc("03", "구현 산출물", "3단계 구현", "2026년 11월 30일(월) ~ 12월 09일(수)")

    d.h1("1. 개발 환경")
    d.table(["항목", "구성"], [
        ["언어 · 런타임", "Python 3.11.x · Node 22 · npm"],
        ["백엔드", "FastAPI 0.162 · uvicorn[standard] · SQLAlchemy 2.1 · PyJWT 2.15 · httpx 0.28 · PyMySQL · pydantic[email] · pytest 9.2 (requirements.txt 통합)"],
        ["프런트", "React 19.3 · Vite · Tailwind CSS 4.3 · react-router-dom 7 · FontAwesome · pretendard · @fontsource-variable/sora"],
        ["실행", "루트 .env 단일 관리(Vite envDir='..') · 백엔드 uvicorn :8000 · 프런트 vite :5173 · DATABASE_URL 비우면 SQLite"],
        ["가상환경", ".venv (pywin32 · PyMuPDF 포함 — 문서 자동화용)"],
    ], widths=[18, 82])
    d.code("""python -m venv .venv && .venv/Scripts/python -m pip install -r requirements.txt
cp .env.example .env
.venv/Scripts/python -m uvicorn backend.app.main:app --reload --port 8000
cd frontend && npm ci && npm run dev""", "로컬 실행(저장소 루트)")

    d.h1("2. 디렉터리 구조")
    d.code("""cognipick/
├── backend/app/
│   ├── main.py            # 앱 조립 · lifespan(시드) · read_only_guard · CORS · /health
│   ├── config.py          # .env 설정(키 · OAuth · Gemini · CORS)
│   ├── database.py        # 엔진 · 세션 · get_db(SQLite 폴백 · TiDB SSL)
│   ├── models.py          # User·Skill·Course·Enrollment·DemandStat·DemandPost·Diagnosis·Notice·DailyMetric
│   ├── security.py        # JWT · PBKDF2 · 역할 상수 · get_current_user · require_* 가드
│   ├── routers/           # auth · content · demand · learn · admin
│   └── services/          # ai.py(Gemini REST+폴백) · catalog_data(시드 원천) · seed.py
├── backend/tests/         # test_api.py (pytest 9개)
├── frontend/src/
│   ├── App.jsx · main.jsx
│   ├── layouts/           # MainLayout · AuthLayout · Header · Footer · FloatingButtons
│   ├── pages/             # Main · Courses · CourseDetail · Demand · Diagnosis · Pick · Tutor
│   │                      # MyPage · Login · Register · OAuthCallback · Info · NotFound · admin/Admin
│   ├── components/        # charts(SVG) · CourseCard · ProtectedRoute · SocialButtons · Logo · ui
│   └── lib/               # api(fetch·token·toast) · site(상수) · photos(출처)
├── .github/workflows/     # ci.yml · deploy.yml   (+ scripts/render-deploy.sh)
├── tools/                 # build_presentation.py(발표자료 생성)
├── docs/                  # 산출물 · 진행일지 · pdf · assets · tools
├── Dockerfile · frontend/Dockerfile · netlify.toml · render 관련 설정 · requirements.txt""", "주요 구조(요지)")

    d.h1("3. 백엔드 구현")
    d.h2("3.1 인증 · 보안")
    d.bullets([
        "JWT(HS256) 발급 · 검증, PBKDF2-SHA256 해시(솔트+반복 횟수 포함 문자열), 비밀번호 규칙 서버 검증",
        "OAuth 3사: /oauth/{provider}/start(state 발급) → /callback(코드 교환 → 사용자 조회/생성 → 프런트 토큰 전달)",
        "admin-login: ADMIN_SECRET_KEY 서버 비교, admin 계정은 비밀번호 없이 키로만 진입",
        "test-login: ENABLE_TEST_LOGIN 시 learner/company/readonly 테스트 계정 발급(기동 시 시드)",
        "read_only_guard 미들웨어: admin_readonly 토큰이면 비-GET /api/* → 403(예외 /api/auth/* · /api/tutor/*)",
    ])
    d.h2("3.2 기능 라우터")
    d.table(["라우터", "구현 내용"], [
        ["content", "강의 목록(q·level·skill 필터, popular 정렬) · 상세(수강 중 진도 포함) · enroll(중복 방지) · progress · me/learning · skills · notices(고정 우선)"],
        ["demand", "overview: 필터(직무·산업·지역) → 월별 시리즈 집계 → TOP 역량·점유율·최근3개월 급상승·워드클라우드·KPI·인사이트 문장. posts: company 전용 등록 → extract_skills/구조화 → 저장·조회"],
        ["learn", "diagnosis questions(직무별 문항, Gemini/문제은행) · submit(점수·갭 저장) · latest · recommend(갭→로드맵·picks) · tutor/chat(SSE + sources)"],
        ["admin", "users 검색·권한 변경·삭제(require_admin) / 조회는 require_admin_read · courses·skills·notices CRUD · monitoring(KPI+시리즈+총계)"],
    ], widths=[12, 88])
    d.h2("3.3 AI 서비스(services/ai.py)")
    d.bullets([
        "httpx 로 Gemini REST 직접 호출: generateContent(단건) · streamGenerateContent(SSE 스트리밍), gemini_enabled() 로 경로 선택",
        "폴백: 진단 문항은 직무별 QUESTIONS 문제은행, 구조화·스킬 추출은 역량 사전 토큰 매칭(extract_skills · tokenize)",
        "추천 로드맵(build_roadmap): 갭 딕셔너리와 수강 중 진도를 받아 강의별 커버 점수 → 상위 6강 picks + 단계 stages + total_weeks",
        "튜터: 질문 토큰·역량 히트로 강의 코퍼스 점수화 → 상위 강의를 sources 로 포함해 SSE 스트리밍",
    ])
    d.h2("3.4 시드 · 기동")
    d.bullets([
        "lifespan: create_all → seed(테스트 계정 3 + 관리자, skills · courses · demand_stats(월×직무×산업×지역) · notices · daily_metrics)",
        "catalog_data: JOBS · INDUSTRIES · REGIONS · SKILL_CATEGORY · SKILL_GROWTH · COURSES · NOTICES — 수요 통계는 성장률 가중으로 월별 생성",
        "DATABASE_URL 이 비어 있거나 플레이스홀더면 SQLite 로 폴백(기동 실패 방지), TiDB 는 certifi CA + DB_SSL",
    ])

    d.h1("4. 프런트엔드 구현")
    d.h2("4.1 공통")
    d.bullets([
        "api.js: fetch 래퍼 — Bearer 토큰 자동 첨부 · ApiError(detail 문구) · 토스트 커스텀 이벤트 · API_BASE(VITE_API_BASE_URL)",
        "site.js: NAV 5개 · ROLE_LABEL · JOBS · 비밀번호 검증 · 난이도 색상 등 공용 상수",
        "MainLayout: 고정 헤더(GNB · 권한별 메뉴) + 햄버거↔X + 우→좌 드로어 + 푸터(팀·GitHub·Pages·출처) + Top 원형 버튼",
        "ProtectedRoute: 미로그인 리다이렉트 · roles 배열 권한 검사(admin 은 admin+admin_readonly)",
        "charts.jsx: 손작성 SVG(라인·바·레이더·워드클라우드) — 외부 차트 라이브러리 0",
    ])
    d.h2("4.2 페이지")
    d.table(["페이지", "구현"], [
        ["Main", "히어로 + 수요 TOP 역량 + 추천 강의 미리보기 + 여정 소개"],
        ["Courses/CourseDetail", "검색·난이도·역량 필터 카드 그리드, 커리큘럼·역량 태그·수강신청·진도 바"],
        ["Demand", "직무·산업·지역 필터 → 월별 트렌드·워드클라우드·TOP 테이블·인사이트"],
        ["Diagnosis/Pick", "직무 선택→문항 응답→점수·갭·준비도, 추천 강의·단계 로드맵(로그인 필요)"],
        ["Tutor", "채팅형 질의응답, SSE 스트리밍 렌더링, 근거 강의 카드"],
        ["MyPage", "수강 강의·진도·학습 이력"],
        ["Admin", "회원(권한·삭제)·강의·역량·공지 탭 + 모니터링 KPI/차트, readonly 는 읽기 전용 배지·버튼 비활성"],
        ["Login/Register", "테스트 계정 원클릭 · 소셜 3사 버튼(브랜드 가이드) · 비밀번호 실시간 검증"],
    ], widths=[22, 78])

    d.h1("5. 테스트")
    d.p("`backend/tests/test_api.py` — TestClient 기반 pytest **9개 전부 통과**.")
    d.table(["테스트", "검증"], [
        ["test_health_and_courses", "/health · 강의 목록 기동/시드 확인"],
        ["test_password_rule", "비밀번호 규칙 서버 검증(약한 비밀번호 400)"],
        ["test_admin_login_requires_key", "ADMIN_SECRET_KEY 없으면 관리자 로그인 불가"],
        ["test_readonly_admin_can_read_not_write", "admin_readonly 조회 가능 · 쓰기 403"],
        ["test_learner_cannot_open_admin", "learner 의 /api/admin 접근 차단"],
        ["test_demand_overview_filters", "직무·산업·지역 필터 집계 동작"],
        ["test_company_structuring", "company 수요 등록 → 역량 구조화 · learner 등록 차단"],
        ["test_diagnosis_and_recommend", "문항 → 제출 → 갭·추천 로드맵"],
        ["test_tutor_streams_with_sources", "튜터 SSE 스트리밍 + sources 포함"],
    ], widths=[42, 58])
    d.caption("검증 명령: .venv/Scripts/python -m pytest backend/tests -q → 9 passed / frontend: npm run build 성공")

    d.h1("6. 트러블슈팅")
    d.table(["증상", "원인", "조치"], [
        ["사용자 클래스를 @apply 하면 빌드 실패", "Tailwind v4 에서 @layer components 는 @apply 대상 아님", "@utility 로 재정의(index.css 디자인 토큰)"],
        ["모바일 드로어가 헤더 안쪽에 붙음", "backdrop-filter 가 fixed 자식의 기준 박스를 변경", "헤더 블러 제거(투명도 유지 위해 배경 강화)"],
        ["GitHub Pages/Render 딥링크 404", "SPA 는 /* → /index.html 필요", "netlify redirects · nginx try_files · Static Rewrite"],
        ["Render 기동 실패", "DATABASE_URL 플레이스홀더/빈 값이 그대로 전달", "플레이스홀더·빈 값 감지 → SQLite 폴백(2단계 결정 반영)"],
    ], widths=[30, 34, 36])
    return d


def output_04() -> Document:
    d = new_doc("04", "배포 산출물", "4단계 배포", "2026년 12월 10일(목) ~ 12월 17일(목)")

    d.h1("1. 배포 아키텍처")
    d.table(["서비스", "플랫폼", "URL", "비고"], [
        ["Frontend", "Render Static Site", "https://cognipick.onrender.com", "npm ci && npm run build → dist, Rewrite /*→/index.html"],
        ["Backend API", "Render Web Service(Docker)", "https://cognipick-api.onrender.com", "루트 Dockerfile, 헬스 /health, 문서 /docs"],
        ["Frontend 데모", "Netlify", "https://cognipick.netlify.app", "저장소 Git 연동, netlify.toml"],
        ["포트폴리오", "GitHub Pages", "https://fsclass-n.github.io/cognipick/", "루트 index.html"],
        ["저장소", "GitHub", "https://github.com/fsclass-n/cognipick", "main = 배포 브랜치"],
    ], widths=[16, 24, 38, 22])
    d.p("배포 원칙: **Deploy Hook URL 을 사용하지 않는다.** `RENDER_API_DEPLOY_HOOK` · `RENDER_FRONTEND_DEPLOY_HOOK` 대신 "
        "GitHub Secret `RENDER_API_KEY` 하나로 Render REST API 를 호출하고, Render 측 Auto-Deploy 는 Off 로 둬 Actions 가 유일한 배포 경로가 되게 했다.")

    d.h1("2. Docker")
    d.h2("2.1 백엔드(저장소 루트 Dockerfile)")
    d.code("""FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements.txt . && RUN pip install -r requirements.txt
COPY backend ./backend
RUN useradd --create-home app && mkdir -p backend/storage && chown -R app:app /app
USER app
EXPOSE 8000
HEALTHCHECK --interval=30s CMD python -c "import os,urllib.request;urllib.request.urlopen(f'http://127.0.0.1:{os.getenv(\\"PORT\\",\\"8000\\")}/health')"
CMD ["sh","-c","uvicorn backend.app.main:app --host 0.0.0.0 --port ${PORT:-8000} --proxy-headers --forwarded-allow-ips='*'"]""",
           "Dockerfile — 비루트 사용자, $PORT 대응, /health 헬스 체크(요지)")
    d.h2("2.2 프런트(frontend/Dockerfile)")
    d.bullets([
        "멀티스테이지: node:22-alpine 에서 npm ci + VITE_API_BASE_URL 빌드 인자로 빌드 → nginx:alpine 에 dist 복사",
        "nginx 설정: SPA fallback(try_files $uri /index.html)",
        "로컬/대체 경로로 사용 가능하나 운영은 Render Static Site(빌드 → dist)를 사용",
    ])

    d.h1("3. CI/CD — GitHub Actions")
    d.h2("3.1 deploy.yml(main push)")
    d.bullets([
        "changes: dorny/paths-filter — api: backend/** · requirements.txt · Dockerfile / web: frontend/**",
        "test-api: backend 변경 시만 pip install → pytest / test-web: frontend 변경 시만 npm ci → npm run build(실배포 주소로 검증)",
        "deploy: 검증 통과 시 .github/scripts/render-deploy.sh 로 해당 Render 서비스만 배포",
        "concurrency 그룹으로 같은 ref 의 중복 배포 직렬화, workflow_dispatch 로 all/api/web 수동 강제 배포 지원",
    ])
    d.h2("3.2 render-deploy.sh")
    d.table(["단계", "동작"], [
        ["1 서비스 조회", "RENDER_API_KEY 로 /services?name= 조회(ID 미지정 시 이름으로 검색), RENDER_API_SERVICE_ID/…로 지정 가능"],
        ["2 설정 점검", "rootDir 이 기대값(백엔드=''=저장소 루트, 프런트=frontend)과 다르면 PATCH 로 자동 교정 — Dockerfile 못 찾는 빌드 실패 예방"],
        ["3 배포 트리거", "POST /services/{id}/deploys → deploy id 반환"],
        ["4 완료 대기", "deploy 상태 폴링(live 까지) · 실패 시 빌드 로그를 Actions 로그에 출력"],
        ["시크릿 없음", "warning 후 skip — 로컬/포크에서 실패하지 않음"],
    ], widths=[20, 80])
    d.h2("3.3 ci.yml")
    d.p("pull_request · develop push → backend(pytest) + frontend(npm run build) 검증만 수행. main 은 deploy.yml 이 검증 후 배포.")

    d.h1("4. 플랫폼 설정")
    d.table(["플랫폼", "설정"], [
        ["Render Web Service", "Runtime Docker · Root Directory 비움(루트 Dockerfile) · Health Check /health · Auto-Deploy Off · env: 3단계 표 참조"],
        ["Render Static Site", "Root frontend · Build npm ci && npm run build · Publish dist · Rewrite /*→/index.html · VITE_API_BASE_URL"],
        ["Netlify", "netlify.toml: base=frontend · publish=dist · ignore='git diff --quiet $CACHED_COMMIT_REF $COMMIT_REF -- . ../netlify.toml'(frontend 변경 시만) · SPA 리다이렉트 · /assets immutable 캐시"],
        ["GitHub", "Secret RENDER_API_KEY · (선택)Variable RENDER_API_SERVICE_ID · RENDER_FRONTEND_SERVICE_ID"],
    ], widths=[20, 80])

    d.h1("5. 운영 점검")
    d.table(["항목", "방법", "결과"], [
        ["헬스", "GET /health", "정상(200)"],
        ["인증", "테스트 로그인 → /me", "JWT 발급 · 역할 확인"],
        ["수요 분석", "/demand 필터 → overview", "시리즈·TOP·워드클라우드 응답"],
        ["진단·추천", "문항 → submit → recommend", "갭·로드맵 생성"],
        ["AI 튜터", "/tutor/chat SSE", "스트리밍 + sources"],
        ["관리자", "admin-login → 모니터링 / readonly 쓰기", "KPI 표시 · readonly 403"],
        ["딥링크/CORS", "하위 경로 새로고침 · 교차 출처 요청", "SPA 정상 · 허용 도메인만"],
    ], widths=[20, 46, 34])
    d.bullets(["무료 플랜 유휴 슬립으로 첫 요청이 지연될 수 있어 시연 전 /health 로 예열한다.",
               "수요 수치는 시드 데이터이며 실수집 파이프라인은 향후 과제임을 서비스 · 발표에 명시한다(정직 원칙)."])

    d.h1("6. 트러블슈팅(배포)")
    d.table(["증상", "원인", "조치"], [
        ["Render Docker 빌드 실패: Dockerfile 없음", "서비스 Root Directory=backend 로 설정되어 루트 Dockerfile 미발견", "render-deploy.sh 가 rootDir 을 API 로 자동 교정"],
        ["API 기동 실패", "DATABASE_URL 에 플레이스홀더/빈 값 전달", "플레이스홀더·빈 값 감지 → SQLite 폴백"],
        ["배포 했는데 반영 안 됨", "Render Auto-Deploy 와 Actions 중복/누락", "Auto-Deploy Off + Actions 단일 경로로 정리"],
        ["훅 URL 관리 부담/유출 위험", "Deploy Hook URL 은 서비스별 비밀 URL", "RENDER_API_KEY 단일 시크릿 + REST API 방식으로 전환"],
    ], widths=[34, 34, 32])
    return d


def output_05() -> Document:
    d = new_doc("05", "피드백 산출물", "5단계 피드백", "2026년 12월 18일(금) ~ 12월 21일(월)")

    d.h1("1. 피드백 반영 — UI/UX 개편")
    d.h2("1.1 디자인 시스템 'Pick Signal'")
    d.bullets([
        "컬러: electric indigo(brand-*) + signal mint(accent) + ink — 밝은 배경엔 text-accent-ink/ink 로 대비 확보",
        "타이포: Sora(제목, @fontsource-variable) + Pretendard(본문) 이원화, FontAwesome 아이콘 통일",
        "시그니처 형태 'Pebble'(조약돌): 로고 배경·파비콘(components/Logo.jsx) · 사진 프레임(pebble) · 회전 점선(pebble-line) · RingMark 워터마크 — 다이아몬드/기타 피크 형태는 사용자 피드백으로 폐기(git 이력)",
        "실사 이미지: Unsplash License 사진을 로컬 WebP 로 최적화해 public/images 에 배치, 매핑·출처는 src/lib/photos.js 와 /info/data-sources 에 표기 — 핫링크·URL 추측 금지",
        "소셜 로그인 버튼을 Kakao/Naver/Google 브랜드 가이드에 맞게 재작성(SocialButtons.jsx)",
    ])
    d.h2("1.2 권한 · 안내 정비")
    d.bullets([
        "admin_readonly 는 관리자 화면을 그대로 조회하되 변경 시 서버 403 + '읽기 전용' 배지·툴팁으로 안내",
        "관리자 진입은 ADMIN_SECRET_KEY 가 필요함을 로그인 화면에 명시(키는 프런트·VITE_ 에 두지 않음)",
        "수요 수치가 시드 데이터임을 화면 · 문서에 명시(정직 원칙)",
    ])

    d.h1("2. 발표자료")
    d.table(["항목", "내용"], [
        ["파일", "docs/cognipick_발표자료.pptx (16장) · docs/presentation.md(구성안 + 대본)"],
        ["생성", "tools/build_presentation.py — 슬라이드 데이터(D) + 레이아웃(s1~s16) → pptx + md 자동 생성"],
        ["디자인", "서비스와 동일한 Pick Signal 토큰 + 하단 Skill Metro 진행선(역=슬라이드), 발표자 노트에 대본 포함"],
        ["화면 캡처", "Playwright 로 실제 앱에서 촬영한 docs/assets/*.png 사용(목업 이미지 아님)"],
        ["발표", "김모란(PM·백엔드), 목표 약 19분 + 질의응답, 수요 수치는 시드·실수집은 로드맵임을 그대로 밝힘"],
    ], widths=[14, 86])
    d.bullets([
        "구성: 표지(QR) → 문제(학습-채용 단절) → 솔루션(수요 분석→진단→Pick) → 데모 흐름 → 아키텍처 → AI 설계·폴백 → 권한/읽기 전용 → 배포 파이프라인 → 트러블슈팅 → 회고·로드맵",
        "면접 어필 포인트: 실배포 동작 · 폴백 설계 · 읽기 전용 관리자 · Deploy Hook 없는 REST API 배포",
    ])

    d.h1("3. 요구사항 충족 점검")
    d.table(["구분", "요구사항", "충족"], [
        ["인증", "이메일+JWT · OAuth 3사 · 테스트/관리자 로그인 · 비밀번호 규칙", "충족"],
        ["학습", "강의 탐색·상세·수강·진도·나의 학습", "충족"],
        ["수요", "직무·산업·지역 필터 대시보드(트렌드·워드클라우드·인사이트) · 기업 등록+AI 구조화", "충족(데이터는 시드)"],
        ["AI", "진단 문항·갭·준비도 · 추천 로드맵 · 튜터 SSE · Gemini/규칙 폴백", "충족"],
        ["관리자", "회원·강의·역량·공지 CRUD · 모니터링 · 읽기 전용 관리자", "충족"],
        ["UI/UX", "공통 레이아웃 · 반응형 · 드로어 · Top 버튼 · 디자인 토큰 · 실사 이미지", "충족"],
        ["배포", "3 도메인 운영 · push 자동 배포(REST API, 훅 미사용) · Docker", "충족"],
        ["품질", "pytest 9 · npm build · 문서/PDF · 발표자료", "충족"],
    ], widths=[14, 70, 16])

    d.h1("4. 운영 방법")
    d.table(["항목", "방법"], [
        ["로컬", "DATABASE_URL 비우고 uvicorn :8000 + vite :5173 (SQLite 자동)"],
        ["배포", "main push → Actions 변경 영역 검증 → Render REST API 배포(또는 Actions → Deploy → Run workflow 수동)"],
        ["관리자", "ADMIN_SECRET_KEY 로 admin-login(키 미등록 시 관리자 로그인 비활성)"],
        ["테스트 관리자", "readonly 테스트 로그인 — 조회만, 변경 403"],
        ["시연 전", "/health 호출로 콜드 스타트 예열 · 테스트 계정으로 전 여정 점검"],
        ["비밀 값", "Render 대시보드 · GitHub Secret 에만, .env.example 은 키 이름만"],
    ], widths=[16, 84])

    d.h1("5. 회고")
    d.h2("5.1 잘된 점")
    d.bullets([
        "폴백을 기본 설계에 넣음 — Gemini·OAuth 키 없이도 전 기능이 동작해 시연 · 평가가 어디서든 가능했다",
        "읽기 전용 관리자를 서버 미들웨어로 강제 — 공개 테스트 계정의 보안 문제를 구조로 해결했다",
        "Deploy Hook 대신 REST API — 배포 스크립트가 서비스 설정(rootDir)까지 자가 교정해 반복 실패를 없앴다",
        "문서 자동화(hwpx_writer + HWP COM + PyMuPDF 검수)로 산출물 표준화와 PDF 변환·검수를 반복 가능하게 했다",
    ])
    d.h2("5.2 아쉬운 점 · 한계")
    d.bullets([
        "수요 수치가 시드 데이터 — 실제 채용 시장 반영도가 낮아 추천 설득력에 한계(실수집 파이프라인 필요)",
        "추천·진단 품질의 정량 지표 부재 — 회귀 테스트와 주관 점검에 의존",
        "무료 플랜 콜드 스타트 · SQLite 단일 파일 — 운영 규모 확장엔 TiDB 전환 필요",
    ])
    d.h1("6. 향후 계획")
    d.table(["우선", "과제", "기대"], [
        ["1", "실수집 파이프라인(채용공고 크롤링 · 공공 API · 정형화) → demand_stats 실데이터화", "수요 분석·추천의 실데이터 기반 전환"],
        ["2", "TiDB 전환 + Alembic 마이그레이션", "운영 데이터 영속성 · 스키마 관리"],
        ["3", "추천·진단 정량 평가셋(정답 기반 지표)", "품질 회귀 방지 · 개선 근거"],
        ["4", "알림 · 수료 인증 · 기업 대시보드 확장", "리텐션 · B2B 가치 강화"],
    ], widths=[8, 56, 36])
    d.p("**정직 원칙**: 본 산출물과 발표는 구현 · 검증된 사실만 기술하며, 수요 수치가 시드 데이터임과 실수집이 로드맵임을 명시한다.")
    return d


OUTPUTS = {"01_기획분석_산출물.hwpx": output_01, "02_설계_산출물.hwpx": output_02, "03_구현_산출물.hwpx": output_03,
           "04_배포_산출물.hwpx": output_04, "05_피드백_산출물.hwpx": output_05}


# ============================================================================ 3. 한글 저장 · PDF · 검수
def hwp_app():
    import win32com.client as win32

    h = win32.Dispatch("HWPFrame.HwpObject")
    h.RegisterModule("FilePathCheckDLL", "FilePathCheckerModule")
    h.XHwpWindows.Item(0).Visible = False
    return h


def hwpx_text(path: Path) -> str:
    xml = zipfile.ZipFile(path).read("Contents/section0.xml").decode("utf-8")
    xml = re.sub(r"<hp:(header|footer)\b.*?</hp:\1>", "", xml, flags=re.S)
    return " ".join(html.unescape(t) for t in re.findall(r"<hp:t>([^<]*)</hp:t>", xml))


def orphan_headings(pdf: Path) -> list[str]:
    """쪽의 마지막 본문 블록이 제목(11pt 이상)이면 = 제목만 쪽 하단에 남은 것"""
    import fitz

    found = []
    doc = fitz.open(pdf)
    for page in list(doc)[:-1]:
        h = page.rect.height
        blocks = [b for b in page.get_text("dict")["blocks"] if b.get("lines") and 60 < b["bbox"][1] < h - 55]
        if not blocks:
            continue
        last = max(blocks, key=lambda b: b["bbox"][3])
        spans = [sp for ln in last["lines"] for sp in ln["spans"] if sp["text"].strip()]
        if spans and max(sp["size"] for sp in spans) >= 10.9:
            found.append(re.sub(r"\s+", " ", "".join(sp["text"] for sp in spans)).strip())
    return found


def verify() -> bool:
    import fitz  # PyMuPDF

    norm = lambda s: re.sub(r"\s+", "", s)
    ok = True
    targets = [DOCS / n for n in JOURNAL] + [OUT_DIR / n for n in OUTPUTS]
    print(f"{'파일':40} {'쪽':>3} {'본문 일치':>9}  글꼴")
    for src in targets:
        pdf = PDF_DIR / (src.stem + ".pdf")
        if not src.exists() or not pdf.exists():
            print("누락:", src.name)
            ok = False
            continue
        doc = fitz.open(pdf)
        pdf_text = norm("".join(p.get_text() for p in doc))
        tokens = [norm(t) for t in re.split(r"\s{2,}| ", hwpx_text(src)) if len(norm(t)) >= 2]
        missing = [t for t in tokens if t not in pdf_text]
        match = 100 * (1 - len(missing) / max(len(tokens), 1))
        fonts = sorted({f[3].split("+")[-1] for p in doc for f in p.get_fonts()})
        bad_fonts = [f for f in fonts if not f.startswith(("MalgunGothic", "Consolas"))]
        blank = [i + 1 for i, p in enumerate(doc) if len(p.get_text().strip()) < 30]
        orphans = orphan_headings(pdf)
        status = "OK" if match >= 99.5 and not bad_fonts and not blank and not orphans else "확인 필요"
        ok &= status == "OK"
        print(f"{src.name:40} {doc.page_count:>3} {match:8.1f}%  {', '.join(fonts)}  {status}"
              + (f" | 빈 쪽 {blank}" if blank else "") + (f" | 하단 제목 {orphans}" if orphans else "")
              + (f" | 누락 예: {missing[:3]}" if missing else ""))
    return ok


def main() -> None:
    if "--verify" not in sys.argv:
        PDF_DIR.mkdir(exist_ok=True)
        for name, rows in JOURNAL.items():
            fill_journal(TEMPLATES / name, DOCS / name, rows)
        tmp = Path(tempfile.mkdtemp())
        h = hwp_app()

        def save(src, dst):
            assert h.Open(str(src), "HWPX", "forceopen:true"), f"열기 실패: {src.name}"
            assert h.SaveAs(str(dst), "HWPX", ""), f"저장 실패: {dst.name}"
            assert h.SaveAs(str(PDF_DIR / (dst.stem + ".pdf")), "PDF", ""), f"PDF 실패: {dst.name}"
            pages = h.PageCount
            h.Clear(1)
            return pages

        try:
            pending = list(OUTPUTS)
            for attempt in range(4):   # 1차 배치 → 하단 제목 검사 → 해당 제목 앞 쪽 나눔 후 재배치
                for name in pending:
                    OUTPUTS[name]().save(TEMPLATES / "산출물_빈양식.hwpx", tmp / name)
                    print("saved", name, "pages", save(tmp / name, OUT_DIR / name), f"(배치 {attempt + 1}차)")
                retry = []
                for name in pending:
                    orphans = orphan_headings(PDF_DIR / (Path(name).stem + ".pdf"))
                    heads = OUTPUTS[name]().headings()
                    new = {hd for hd in heads for o in orphans if re.sub(r"\s+", "", hd) == re.sub(r"\s+", "", o)}
                    if new - BREAKS.setdefault(name[:2], set()):
                        BREAKS[name[:2]] |= new
                        retry.append(name)
                        print("  쪽 나눔 추가:", name, sorted(new))
                pending = retry
                if not pending:
                    break
            for name in JOURNAL:
                print("saved", name, "pages", save(DOCS / name, DOCS / name))
        finally:
            h.Quit()
            shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(0 if verify() else 1)


if __name__ == "__main__":
    main()
