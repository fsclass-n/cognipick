# cognipick

**기업이 찾는 역량을 데이터로 읽고, 내 역량과 맞붙여 지금 먼저 배울 강의를 골라주는 AI 학습 플랫폼**

![Python](https://img.shields.io/badge/Python_3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React 19](https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black)
![Tailwind CSS v4](https://img.shields.io/badge/Tailwind_v4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![SQLite | TiDB](https://img.shields.io/badge/SQLite_|_TiDB-4479A1?style=flat-square&logo=mysql&logoColor=white)

[![CI](https://github.com/fsclass-n/cognipick/actions/workflows/ci.yml/badge.svg)](https://github.com/fsclass-n/cognipick/actions/workflows/ci.yml)
[![Deploy](https://github.com/fsclass-n/cognipick/actions/workflows/deploy.yml/badge.svg)](https://github.com/fsclass-n/cognipick/actions/workflows/deploy.yml)
[![Render](https://img.shields.io/badge/Deployed_on-Render-46E3B7?style=flat-square&logo=render&logoColor=white)](https://cognipick-api.onrender.com/health)
[![Netlify](https://img.shields.io/badge/Demo-Netlify-00C7B7?style=flat-square&logo=netlify&logoColor=white)](https://cognipick.netlify.app)

### 👉 [포트폴리오 바로가기 — https://fsclass-n.github.io/cognipick/](https://fsclass-n.github.io/cognipick/)

> AI 기반 지능형 학습 플랫폼 & 기업 수요 분석 비즈니스 플랫폼 · 3조 팀 프로젝트 (김모란(조장) · 박미금 · 이오리 · 홍기흥)

---

## 01. 프로젝트 소개

**cognipick**(Cognition + Pick)은 기업 채용·직무 데이터를 분석해 '기업이 실제로 요구하는 역량'을 도출하고, 학습자의 **AI 역량 진단** 결과와 맞붙여 **맞춤형 학습 경로와 콘텐츠를 골라(Pick) 추천**하는 B2B/B2C 지능형 학습 플랫폼입니다.

### 해결하는 문제

- 학습자는 기업이 원하는 역량을 모른 채 강의를 고릅니다 → 기업 수요 데이터를 **역량 단위로 구조화**해 공개합니다.
- 자기 역량 수준을 객관적으로 알기 어렵습니다 → 직무별 **AI 역량 진단**으로 점수와 요구 수준의 **갭(Gap)** 을 산출합니다.
- 추천만 있고 학습이 끊깁니다 → 수강 · 진도 · AI 튜터 · 관리자 운영까지 **하나의 서비스**로 연결합니다.

### 핵심 가치

> '무엇을 배울까'의 답을 감이 아니라 **기업 수요 데이터와 내 역량 갭(Gap)** 으로 제시합니다.

---

## 02. 핵심 기능

| 기능 | 설명 | 구현 |
|---|---|---|
| **기업 수요 분석** | 직무 · 산업 · 지역 필터로 요구 역량 TOP, 월별 트렌드, 급상승 역량, 워드클라우드, 자동 인사이트 | `demand_stats` 월×직무×산업×지역×역량 집계 쿼리 (`/api/demand/overview`) |
| **AI 역량 진단** | 직무별 진단 문항 → 점수 · 요구 수준 대비 갭 · 준비도 | Gemini 문항 생성 / 문제은행 폴백 (`/api/learn/diagnosis/*`) |
| **맞춤 학습 Pick** | 갭을 메우는 추천 강의 6개 + 단계별 로드맵 + 예상 기간 | 갭×강의 역량 커버리지 스코어링 (`/api/learn/recommend`) |
| **AI 튜터** | 학습 콘텐츠 기반 질의응답, 실시간 스트리밍, 근거 강의 출처 | SSE 스트리밍 + 강의 코퍼스 토큰 검색 (`/api/learn/tutor/chat`) |
| **학습 운영** | 강의 탐색 · 수강신청 · 진도 · 나의 학습 현황 | `/api/content/*` |
| **관리자** | 회원 권한 · 강의 · 역량 · 공지 CRUD + 모니터링 대시보드 | `/api/admin/*`, `daily_metrics` KPI/시리즈 |
| **읽기 전용 관리자** | 관리자 화면 전부 조회, 변경은 서버에서 403 | `read_only_guard` 미들웨어 |
| **기업 수요 등록** | 기업 담당자가 요구사항 입력 → AI가 역량·수준으로 구조화 | `/api/demand/posts` (company 역할) |

> **정직 원칙**: 배포본의 수요 수치는 공공 데이터 분포를 모사한 **시드 데이터**입니다. 실제 채용공고 수집 파이프라인은 로드맵입니다.

---

## 03. 프로젝트 결과물

| 구분 | 자료 | 링크 |
|---|---|---|
| 🌐 서비스 | 실제 배포 서비스 | [cognipick.onrender.com](https://cognipick.onrender.com) |
| 🔌 API | 백엔드 · API 문서 | [cognipick-api.onrender.com](https://cognipick-api.onrender.com) · [/docs](https://cognipick-api.onrender.com/docs) |
| 🖥️ 데모 | Netlify 프런트 데모 | [cognipick.netlify.app](https://cognipick.netlify.app) |
| 📖 포트폴리오 | GitHub Pages | [fsclass-n.github.io/cognipick](https://fsclass-n.github.io/cognipick/) |
| ▶ 온라인 발표 | 브라우저에서 바로 발표 (전체 화면 · 발표자 보기) | [present.html](https://fsclass-n.github.io/cognipick/present.html) |
| 📊 발표 | 발표 자료 (16장) | [docs/cognipick_발표자료.pptx](docs/cognipick_발표자료.pptx) · [발표 대본](docs/presentation.md) |
| 📄 문서 | 진행일지 · 산출물 · PDF | [docs/](docs/) · [docs/pdf/](docs/pdf/) |
| 🎬 시연 영상 | 발표·시연 영상 | `[제작 예정]` |
| 💻 소스 | 소스코드 | [github.com/fsclass-n/cognipick](https://github.com/fsclass-n/cognipick) |

**테스트 계정** — 로그인 페이지의 간편 로그인 버튼: 학습자 / 기업 담당자 / 테스트 관리자(읽기 전용)

---

## 04. 서비스 시연

실제 배포 서비스를 Playwright로 촬영한 화면입니다 (목업 아님).

| 메인 | 기업 수요 분석 | AI 역량 진단 |
|---|---|---|
| ![메인](docs/assets/home.png) | ![수요 분석](docs/assets/demand.png) | ![진단](docs/assets/diagnosis.png) |

| 맞춤 학습 Pick | AI 튜터 | 관리자 |
|---|---|---|
| ![Pick](docs/assets/pick.png) | ![튜터](docs/assets/tutor.png) | ![관리자](docs/assets/admin.png) |

<details><summary>로그인 · 모바일 화면</summary>

| 로그인 | 모바일 메인 | 모바일 드로어 |
|---|---|---|
| ![로그인](docs/assets/login.png) | ![모바일](docs/assets/m_home.png) | ![드로어](docs/assets/m_drawer.png) |

</details>

**이용 흐름** — 회원가입/간편 로그인 → `/demand` 에서 기업 수요 확인 → `/diagnosis` 로 역량 진단 → `/pick` 에서 갭 기반 로드맵 확인 → 강의 수강 · 진도 관리(`/mypage`) → 막히면 `/tutor` 에 질문

---

## 05. 기술 스택

| 영역 | 기술 | 역할 · 선택 이유 |
|---|---|---|
| **Frontend** | React 19 + Vite + React Router 7 | SPA 컴포넌트 재사용, 빠른 HMR·빌드 |
| | Tailwind CSS v4 | `@utility` 디자인 토큰으로 'Pick Signal' 디자인 시스템화 |
| | 손작성 SVG 차트 (`components/charts.jsx`) | 외부 차트 라이브러리 없이 번들 경량화 — 라인/바/레이더/워드클라우드 직접 구현 |
| | Sora + Pretendard, FontAwesome | 상용 EdTech 수준 타이포·아이콘 일관성 |
| **Backend** | Python 3.11 + FastAPI | 비동기, Pydantic 검증, 자동 API 문서(`/docs`), 의존성 주입으로 권한 강제 |
| | SQLAlchemy 2.x | DB 추상화 — SQLite↔TiDB 를 URL 하나로 전환 |
| | PyJWT + PBKDF2-SHA256 | 무상태 인증, 안전한 비밀번호 해시 |
| | httpx | Gemini REST 직접 호출 (SDK 없이 generateContent · streamGenerateContent) |
| **Database** | SQLite(기본) / TiDB Cloud(mysql+pymysql) | 로컬·테스트는 무설정, 운영은 `DATABASE_URL`만 교체. TiDB 는 `DB_SSL=true` 필수 |
| **AI** | Google Gemini (`gemini-2.5-flash`) | 문항 생성 · 구조화 · 튜터 스트리밍. 키 없으면 **규칙 기반 폴백**이 같은 계약으로 동작 |
| **배포** | Render (Web Service · Static Site) | Docker 지원 · 무료 플랜 · 헬스 체크 |
| | Netlify | 프런트 데모, `frontend/` 변경 시에만 빌드 |
| | GitHub Actions | 변경 영역 감지 → 검증 → **Render REST API** 배포 (Deploy Hook 미사용) |
| **도구** | pytest · Playwright · 한글 COM 자동화 · PyMuPDF | 회귀 테스트, 실화면 캡처, 산출물 문서·PDF 자동 생성 |

**왜 이 구조인가** — 외부 키(Gemini·OAuth)가 없어도 전 기능이 동작하도록 **폴백을 기본 설계**에 넣었습니다. 평가 환경·시연 환경 어디서든 서비스가 멈추지 않고, 키만 등록하면 같은 API가 실모델로 전환됩니다.

---

## 06. 시스템 아키텍처

```mermaid
flowchart LR
    subgraph Client["Client (Browser)"]
        SPA["React SPA<br/>Main / Courses / Demand<br/>Diagnosis / Pick / Tutor / Admin"]
    end

    subgraph Netlify["Netlify (데모)"]
        NS["Static hosting"]
    end

    subgraph Render["Render"]
        WEB["Static Site<br/>cognipick.onrender.com"]
        API["Web Service (Docker)<br/>cognipick-api.onrender.com"]
    end

    subgraph APIbox["FastAPI (backend.app)"]
        MW["read_only_guard<br/>admin_readonly → 403"]
        R1["routers/auth<br/>JWT · OAuth · test/admin login"]
        R2["routers/content<br/>courses · enroll · learning"]
        R3["routers/demand<br/>overview · posts"]
        R4["routers/learn<br/>diagnosis · recommend · tutor"]
        R5["routers/admin<br/>users · courses · monitoring"]
        AI["services/ai.py<br/>Gemini REST + 규칙 폴백"]
        SEED["services/seed.py<br/>catalog_data 시드"]
    end

    DB[("SQLite / TiDB<br/>9 tables")]
    GEM{{"Google Gemini API<br/>generateContent · streamGenerateContent"}}
    OAUTH{{"OAuth Providers<br/>Google · Naver · Kakao"}}

    SPA -->|HTTPS + Bearer JWT| API
    NS --> WEB
    API --> MW --> R1 & R2 & R3 & R4 & R5
    R3 & R4 --> AI
    R1 --> OAUTH
    AI -->|성공| GEM
    AI -.->|키 없음/실패| AI
    R2 & R3 & R4 & R5 --> DB
    SEED --> DB

    subgraph CI["GitHub Actions"]
        ACT["paths-filter → pytest / npm build<br/>→ render-deploy.sh (Render REST API)"]
    end
    CI -.->|main push| ACT
    ACT -->|RENDER_API_KEY| API & WEB
```

**요청 흐름** — 브라우저가 `VITE_API_BASE_URL`로 API를 호출하면 `read_only_guard` 미들웨어가 먼저 `admin_readonly` 토큰의 비-GET 요청을 차단하고, 라우터별 의존성(`require_admin` · `require_company` 등)이 역할을 검증한 뒤 SQLAlchemy를 통해 DB에 접근합니다. AI 기능은 `services/ai.py`가 Gemini를 우선 호출하고, 키가 없거나 실패하면 규칙 기반 폴백이 같은 응답 형식을 반환합니다.

---

## 07. 데이터베이스 설계

```mermaid
erDiagram
    users ||--o{ enrollments : "수강"
    users ||--o{ diagnoses : "진단"
    users ||--o{ demand_posts : "수요 등록"
    courses ||--o{ enrollments : "수강됨"

    users {
        int id PK
        string email UK "로그인 ID"
        string role "learner/company/admin/admin_readonly"
        string provider "local/google/naver/kakao"
        string password_hash "PBKDF2 (소셜은 null)"
        string target_job "목표 직무"
        bool is_active
    }
    skills {
        int id PK
        string name UK "역량 태그"
        string category
    }
    courses {
        int id PK
        string title
        string level "입문/중급/심화"
        int hours
        json skills "연관 역량 태그"
        json curriculum
        int learners
    }
    enrollments {
        int id PK
        int user_id FK
        int course_id FK
        int progress "0-100"
    }
    demand_stats {
        int id PK
        string month "YYYY-MM"
        string job
        string industry
        string region
        string skill
        int count "공고 건수(시드)"
    }
    demand_posts {
        int id PK
        int user_id FK "company 역할"
        string job
        text requirements "원문"
        json structured "AI 구조화 결과"
    }
    diagnoses {
        int id PK
        int user_id FK
        string job
        json scores "역량별 점수"
    }
    notices {
        int id PK
        string title
        bool pinned "고정 공지 우선"
    }
    daily_metrics {
        int id PK
        date day UK
        int collected
        int analysis_total
        int analysis_ok
        int reco_impressions
        int reco_clicks
        float avg_progress
        float completion_rate
    }
```

**설계 특징** — 역량 태그는 별도 매핑 테이블 대신 `courses.skills` JSON 배열로 두어 MVP에서 조인 비용 대신 유연성을 택했습니다. `demand_stats`는 월×직무×산업×지역×역량의 다차원 집계 테이블로, overview API가 그룹핑해 트렌드·점유율·급상승을 한 번에 계산합니다.

---

## 08. 프로젝트 구조

```text
cognipick/
├── backend/app/
│   ├── main.py            # 앱 조립 · lifespan(시드) · read_only_guard · CORS · /health
│   ├── config.py          # .env 설정 (키 · OAuth · Gemini · CORS)
│   ├── database.py        # 엔진 · 세션 · get_db (SQLite 폴백 · TiDB SSL)
│   ├── models.py          # 9개 테이블 (users … daily_metrics)
│   ├── security.py        # JWT · PBKDF2 · 역할 상수 · get_current_user · require_* 가드
│   ├── routers/           # auth · content · demand · learn · admin
│   └── services/          # ai.py (Gemini REST + 폴백) · catalog_data · seed.py
├── backend/tests/         # test_api.py — pytest 9개
├── frontend/src/
│   ├── App.jsx            # 라우트: MainLayout / AuthLayout / ProtectedRoute
│   ├── layouts/           # Header(GNB·드로어) · Footer · FloatingButtons · Main/AuthLayout
│   ├── pages/             # Main · Courses · CourseDetail · Demand · Diagnosis · Pick · Tutor
│   │                      # MyPage · Login · Register · OAuthCallback · Info · NotFound · admin/Admin
│   ├── components/        # charts(SVG) · CourseCard · ProtectedRoute · SocialButtons · Logo
│   └── lib/               # api(fetch·token·toast) · site(상수) · photos(출처)
├── .github/
│   ├── workflows/         # ci.yml · deploy.yml
│   └── scripts/           # render-deploy.sh
├── tools/                 # build_presentation.py (발표자료 자동 생성)
├── docs/                  # 발표자료.pptx · presentation.md · assets(실화면 캡처)
│   ├── 산출물/ · pdf/     # 단계별 산출물 HWPX + PDF
│   └── tools/             # build_docs.py · hwpx_writer.py (문서 자동화)
├── index.html             # GitHub Pages 포트폴리오
├── Dockerfile             # 백엔드 (Render Web Service, 저장소 루트 컨텍스트)
├── frontend/Dockerfile    # 프런트 (node → nginx, 대체 배포 경로)
├── netlify.toml · requirements.txt · .env.example
```

---

## 09. 핵심 기능 구현

### 인증 · 권한 (4역할)

- `learner` / `company` / `admin` / `admin_readonly` 역할을 `security.py` 상수로 정의하고, 라우터 의존성(`get_current_user` · `require_company` · `require_admin` · `require_admin_read`)이 검증합니다.
- 이메일 가입은 비밀번호 규칙(영문 대소·숫자·특수문자 8자+)을 **프런트·서버 이중 검증**, 해시는 PBKDF2-SHA256.
- OAuth 3사는 `/oauth/{provider}/start`(state 발급) → `/callback`(코드 교환 → 사용자 조회/생성 → 프런트로 토큰 전달) 실연동 구조입니다.
- 관리자는 `ADMIN_SECRET_KEY`를 서버에서 비교해 진입 — **프런트 코드·`VITE_*` 변수에 키를 두지 않습니다.**

### 읽기 전용 관리자 (`read_only_guard`)

공개 테스트 계정에 쓰기 권한이 있으면 누구나 데이터를 바꿀 수 있어, `admin_readonly` 토큰의 비-GET `/api/*` 요청을 미들웨어에서 **403으로 일괄 차단**합니다(예외: `/api/auth/*` 로그인 계열, `/api/tutor/*` 조회형 대화). 프런트는 `readOnly` 플래그로 버튼을 비활성화하는 보조 장치일 뿐, 강제는 서버가 합니다.

### 기업 수요 분석 집계

`demand_stats`(월×직무×산업×지역×역량)를 필터 조건으로 그룹핑해 **월별 시리즈 · TOP 역량·점유율 · 최근 3개월 급상승 역량 · 워드클라우드 가중치 · KPI · 자연어 인사이트**를 한 응답으로 반환합니다(`/api/demand/overview`).

### AI 진단 · 추천 (`/api/learn`)

- 진단 문항은 Gemini가 생성하거나 직무별 문제은행이 제공합니다(응답에 `engine` 표기).
- 제출하면 역량별 점수를 저장하고, `demand_stats`의 요구 수준과 비교해 **갭(Gap)** 을 계산합니다.
- 추천은 갭이 큰 역량을 커버하는 강의에 점수를 매겨 상위 6개(`picks`)와 단계별 로드맵(`stages` · `total_weeks`)을 반환합니다.

### AI 튜터 (SSE 스트리밍)

`/api/learn/tutor/chat`은 질문 토큰과 역량 태그로 강의 코퍼스를 점수화해 근거 강의(`sources`)를 고르고, `streamGenerateContent` SSE로 응답을 스트리밍합니다. Gemini가 없으면 규칙 기반으로 같은 형식의 스트림을 반환합니다.

### 배포 파이프라인 (Deploy Hook 미사용)

`main` push → `dorny/paths-filter`가 `backend/**`·`frontend/**` 변경을 감지 → 해당 영역만 pytest/npm build 검증 → `render-deploy.sh`가 `RENDER_API_KEY`로 Render REST API를 호출(서비스 조회 → rootDir 자동 교정 → 배포 트리거 → live 폴링). `RENDER_API_DEPLOY_HOOK`/`RENDER_FRONTEND_DEPLOY_HOOK`은 사용하지 않고 Render Auto-Deploy는 Off입니다.

---

## 10. 기술적 문제 해결

| # | Problem | Cause | Solution | Result |
|---|---|---|---|---|
| 1 | Render Docker 빌드 실패 — `Dockerfile`을 못 찾음 | 서비스 Root Directory가 `backend`로 설정되어 루트 Dockerfile 미발견 | `render-deploy.sh`가 서비스 설정을 API로 조회·`rootDir`을 자동 교정 후 배포 | 반복적인 설정 실패를 스크립트가 자가 교정 ([fix 커밋](https://github.com/fsclass-n/cognipick/commits/main)) |
| 2 | 운영 기동 실패 | `DATABASE_URL`에 플레이스홀더/빈 값이 그대로 전달 | 플레이스홀더·빈 값 감지 → SQLite 폴백 | 환경 변수 실수에도 기동 보장 |
| 3 | Deploy Hook URL 관리 부담·유출 위험 | 서비스별 비밀 URL 관리 | `RENDER_API_KEY` 단일 시크릿 + REST API 방식으로 전환, Auto-Deploy Off | 배포 경로 단일화 · 대기·로그·설정 교정까지 자동화 |
| 4 | Tailwind v4에서 `@apply`로 사용자 클래스 사용 불가 | v4는 `@layer components`를 `@apply` 대상으로 인식 안 함 | 재사용 클래스를 `@utility`로 재정의(`index.css`) | 'Pick Signal' 토큰을 Tailwind 문법 그대로 사용 |
| 5 | 모바일 드로어가 헤더 안쪽에 붙어 나옴 | 헤더의 `backdrop-filter`가 `fixed` 자식의 containing block을 변경 | 헤더 블러 제거(투명도는 배경으로 보완) | 우→좌 슬라이드 드로어 정상 동작 |
| 6 | 외부 키 없이는 AI 기능 시연 불가 | Gemini/OAuth 미설정 환경이 평가·CI에 존재 | 문제은행·역량 사전 토큰 매칭·규칙 응답 **폴백을 기본 설계에 포함** | 키 없이도 전 기능 동작, 키 등록 시 실모델로 전환 |
| 7 | SPA 하위 경로 새로고침 404 | 정적 호스팅은 `/courses` 같은 경로의 파일이 없음 | Netlify `redirects` · nginx `try_files` · Render Rewrite `/*→/index.html` | 딥링크 정상 |

---

## 11. 성능 · 품질

- **번들 경량화**: 외부 차트 라이브러리 대신 손작성 SVG(`charts.jsx`) — 목업 없이 실서비스 차트 유지
- **정적 자산 캐시**: `/assets/*`에 `Cache-Control: immutable` (netlify.toml)
- **배포 최소화**: paths-filter로 변경 영역만 검증·배포, Netlify `ignore`로 `frontend/` 변경 시에만 빌드
- **이미지**: Unsplash License 사진을 로컬 WebP로 최적화해 자체 호스팅(핫링크 없음)
- **테스트**: pytest 9개(권한·읽기 전용·수요 필터·구조화·진단/추천·튜터 SSE) + 프런트 `npm run build` CI 검증
- `[측정 필요]` API 응답 시간·DB 쿼리 성능의 정량 지표는 아직 없습니다 — 향후 과제

---

## 12. 팀원 역할 및 기여도

| 이름 | 역할 | 담당 |
|---|---|---|
| **김모란 (조장)** | PM · 백엔드 | 총괄 · 일정, FastAPI 구조 · 인증/권한 · API 설계, DB 모델링, 발표 |
| **박미금** | 프런트엔드 · UI/UX | 화면 설계 · 'Pick Signal' 디자인 토큰, React + Tailwind 구현, 반응형 |
| **이오리** | 데이터 수집 · 분석 | 수요 데이터 체계 · 시드/집계 설계, 모니터링 지표, 분석 근거 |
| **홍기흥** | AI · 인프라 | Gemini 연동 · 폴백 · 프롬프트, 추천/튜터 로직, Docker · CI/CD · 배포 |

**협업** — `main` 배포 브랜치, `feat:`/`fix:`/`docs:` 접두어 커밋, GitHub Actions로 PR 검증

---

## 13. 실행 방법

```bash
# 1. 백엔드
python -m venv .venv && .venv/Scripts/python -m pip install -r requirements.txt
cp .env.example .env            # DATABASE_URL 비우면 SQLite 자동 사용
.venv/Scripts/python -m uvicorn backend.app.main:app --reload --port 8000

# 2. 프런트엔드 (새 터미널)
cd frontend && npm ci && npm run dev     # http://localhost:5173

# 3. 테스트
.venv/Scripts/python -m pytest backend/tests -q   # 9 passed
cd frontend && npm run build
```

**환경 변수** — `.env.example`에 등록 위치별로 표시. 핵심: `JWT_SECRET_KEY` · `ADMIN_SECRET_KEY` · `DATABASE_URL`(비우면 SQLite) · `GEMINI_API_KEY`(비우면 규칙 폴백) · `GOOGLE/NAVER/KAKAO_CLIENT_*` · `VITE_API_BASE_URL`

**자동 배포** — `main` push 시 변경 영역만 검증·배포. 최초 1회: Render 서비스 생성(Auto-Deploy **Off**) → GitHub Secret `RENDER_API_KEY` 등록. Deploy Hook은 사용하지 않습니다.

---

## 14. 향후 개선

1. **실수집 파이프라인** — 채용공고 크롤링 · 공공 API → `demand_stats` 실데이터화 (최우선)
2. **TiDB 전환 + Alembic 마이그레이션** — 운영 데이터 영속성 · 스키마 버전 관리
3. **추천·진단 정량 평가셋** — 정답 기반 품질 지표로 회귀 방지
4. **알림 · 수료 인증 · 기업 대시보드 확장** — 리텐션 · B2B 가치 강화
5. **시연 영상 제작** — 발표·시연 영상 촬영 후 README/포트폴리오에 연결

---

<sub>© 2026 cognipick — 3조 (김모란 · 박미금 · 이오리 · 홍기흥) · [K-Digital] 심화_생성형 AI와 AWS 클라우드를 활용한 풀스택 & 자동화 실무 개발 Final-Project</sub>
