# cognipick GitHub Pages 포트폴리오(index.html) 제작 프롬프트

아래 `---` 사이를 생성형 AI(코딩 에이전트)에게 그대로 전달합니다.
사실 정보는 저장소 `fsclass-n/cognipick` `main`(커밋 `3d1352a`)에서 2026-12-01에 확인한 값입니다.

---

## 1. 역할과 목표

당신은 시니어 프런트엔드 엔지니어이자 **교재·에디토리얼 디자이너 출신 포트폴리오 아트 디렉터**입니다.
GitHub Pages 주소 **https://fsclass-n.github.io/cognipick/** 에서 바로 열리는 **단일 `index.html` 포트폴리오**를 만들어 주세요.

목표는 이렇습니다. 면접관이 첫 화면에서 "강의 교재를 펼쳤다"고 느낍니다. 스크롤을 내리며 차시(Lesson)를 하나씩 "수강"하고, 1분 안에 **"cognipick이 무엇이고, 어떻게 동작하고, 실제로 돌아가는가"**를 이해합니다. 마지막 장에서 **수료증**(자료 모음)을 받아 나갑니다.

- 주제: **cognipick — AI 기반 지능형 학습 플랫폼 개발 및 운영 시스템 & 기업 수요 분석 비즈니스 플랫폼 (B2B/B2C EdTech)**
- 슬로건: **"기업이 찾는 역량을 데이터로 Pick"** (발표자료 표지 문구와 같음)
- 페이지가 증명할 것
  1. 기업 수요 데이터를 **역량 단위**로 구조화하고, 학습자 진단 점수와의 **갭(Gap)**으로 추천한다
  2. 수요 분석 → 진단 → Pick 로드맵 → 수강·진도 → AI 튜터가 **하나의 여정**으로 이어진다
  3. 학습자 화면뿐 아니라 **운영 시스템**(회원·콘텐츠·역량·공지 관리, 모니터링, 권한, 배포)까지 갖췄다
  4. 테스트 관리자 차단을 버튼 숨기기로 끝내지 않고 **서버 미들웨어(`read_only_guard`)가 403으로 최종 방어**한다
  5. Gemini·OAuth 키가 없어도 전 기능이 동작하는 **폴백 설계**, 그리고 시드 데이터를 숨기지 않는 **정직한 엔지니어링**

## 2. 현재 저장소 상태 (먼저 확인하고 보존)

| 항목 | 현재 상태 | 처리 |
|---|---|---|
| Pages 배포 방식 | 워크플로(`ci.yml` · `deploy.yml`)에 **Pages 잡 없음**. 루트 `index.html`을 **브랜치 배포**(Settings → Pages → `main` / `/ (root)`)로 서빙하는 구조. **활성화 여부 [확인 필요]** | 방식 유지. 새 페이지는 **루트 `index.html`**에 작성. 워크플로는 수정하지 않음 |
| 기존 Pages | 루트 `index.html`(다크 인디고 카드형 1차 포트폴리오, 커밋 `3d1352a`) | 새 디자인으로 **교체**(이력은 git에 남음) |
| 영상 | **없음** (저장소에 mp4·srt·vtt 0개) | 영상 섹션은 **"녹화 예정" 슬레이트**로 구현. 파일이 생기면 `VIDEOS` 배열의 `src`만 채우면 재생되게 → 6절 |
| 발표자료 | `docs/cognipick_발표자료.pptx` (**16장**, 목표 19분 20초) + `docs/presentation.md`(장별 누적 시각 · 대본) | 다운로드 링크 + 강의 차시표의 근거 |
| 스크린샷 (실제 화면) | `docs/assets/` 12장 — 데스크톱 2160×1350: `home`(887KB) · `demand` · `diagnosis` · `pick` · `tutor` · `admin` · `admin_users` · `login`(978KB), `admin_ro` 2160×1140, 모바일 585×1266: `m_home` · `m_drawer` · `m_login` | 갤러리·차시 카드에 사용. 첫 로딩 용량 때문에 **1600px WebP 사본**을 `docs/assets/web/`에 생성(원본 보존) |
| **스톡 사진** | `frontend/public/images/*.webp` — 서비스용 **Unsplash 사진**(출처 `frontend/src/lib/photos.js`) | 포트폴리오에서 **사용 금지** |
| 산출물 | `docs/산출물/0{1~5}_*_산출물.hwpx` 5종, `docs/프로젝트_진행일지_{1~5}단계_*.hwpx` 5종, `docs/pdf/` PDF 10개 | 자료 섹션 링크 (GitHub blob/tree 절대 URL) |
| 링크 제외 대상 | `docs/산출물/요구사항_명세서.md` — 다른 프로젝트(jobpick) 내용, git 미추적 | **링크·언급 금지** |
| README | 루트 `README.md`(포트폴리오형, 14개 섹션, 배지 10개) | **재작성 금지**. 9절 항목만 보강 |
| About | Description · Topics 8개 · Website=`https://fsclass-n.github.io/cognipick/` 설정 완료 | 변경 금지 |

**금지:** 기존 파일 삭제·이동, 없는 영상·화면·수치 만들기, AI 생성 이미지·스톡 이미지 넣기, 실제 관리자 보안 키·비밀번호 노출, 다이아몬드·기타 피크 모양(사용자가 거부한 형태).

## 3. 프로젝트 사실 (변경 금지)

- **팀 4인 (3조)**
  - **김모란** — 조장 · PM · 백엔드. FastAPI 구조, 인증·권한·API, DB 모델링, **발표자**
  - **박미금** — 프런트엔드 · UI/UX. 'Pick Signal' 디자인 토큰, React + Tailwind v4, 반응형
  - **이오리** — 데이터 수집 · 분석. 수요 데이터 체계, 시드·집계, 모니터링 지표
  - **홍기흥** — AI · 인프라. Gemini 연동·폴백, 추천·튜터 로직, Docker · GitHub Actions · Render 배포
- **스택**
  - Frontend: React 19 · Vite · Tailwind CSS v4 · React Router 7 · FontAwesome · Sora + Pretendard. 차트는 **직접 그린 SVG**(`components/charts.jsx`, 차트 라이브러리 없음)
  - Backend: Python 3.11 · FastAPI · SQLAlchemy 2.x · PyJWT · PBKDF2-SHA256 · httpx(Gemini REST를 직접 호출)
  - DB: SQLite(기본) / TiDB Cloud(`DATABASE_URL`만 교체, `DB_SSL=true`). 테이블 **9개**: `users` · `skills` · `courses` · `enrollments` · `demand_stats` · `demand_posts` · `diagnoses` · `notices` · `daily_metrics`
  - AI: Google Gemini(`gemini-2.5-flash`, generateContent · streamGenerateContent). 키가 없으면 **규칙 기반 폴백**이 같은 형식의 응답을 반환
  - Infra: 저장소 루트 `Dockerfile` → Render Web Service. Render Static Site. Netlify 데모. GitHub Actions `deploy.yml`(paths-filter → pytest/npm build → `.github/scripts/render-deploy.sh`) — **Render REST API + `RENDER_API_KEY` 하나만 사용, Deploy Hook 미사용, Render Auto-Deploy Off**
- **구조 수치:** 사용자 역할 4 · API 라우터 5(`auth` · `content` · `demand` · `learn` · `admin`) · 프런트 페이지 14 · 테이블 9 · pytest **9개 통과** · 발표 16장
- **도메인 시드** (`backend/app/services/catalog_data.py`)
  - 직무 6: 데이터 분석가 · AI/ML 엔지니어 · 백엔드 · 프런트엔드 · 클라우드/DevOps · 데이터 엔지니어
  - 역량 18 · 강의 18 · 산업 4 · 지역 4
- **알고리즘** (`backend/app/routers/learn.py`, `demand.py`)
  - 문항 점수: 정답이면 60, 오답이면 0에 `자신감(1~5) × 8`을 더함. 답하지 않은 역량은 20점
  - 요구 수준: 직무별 최근 3개월 공고 빈도를 `55 + 40 × c / max`로 정규화
  - 갭 = `max(0, 요구 수준 − 점수)`. 준비도 = `Σ min(점수, 요구) / Σ 요구 × 100`
  - 추천 점수 = `강의가 덮는 갭의 합 × 난이도 계수(입문 1.0 · 중급 0.95 · 심화 0.85) / (1 + 학습시간/40)`
  - 매칭률 = `min(99, round(60 + 39 × 점수 / 최고점))`
  - 로드맵: 입문 → 중급 → 심화 3단계, 단계당 최대 3강, 주수 = `max(1, round(시간 합 / 6))`
- **권한 4종**
  - `learner`, `company`(수요 등록)
  - `admin`: `ADMIN_SECRET_KEY`로만 진입, 전체 CRUD
  - `admin_readonly`: 관리자 화면 조회만 가능. 비-GET `/api/*` 요청은 미들웨어가 403. 예외는 `/api/auth/*`, `/api/tutor/*`
- **배포 URL**
  - 서비스 `https://cognipick.onrender.com`
  - API `https://cognipick-api.onrender.com` (`/health`, `/docs`)
  - 데모 `https://cognipick.netlify.app`
  - GitHub `https://github.com/fsclass-n/cognipick` · Pages `https://fsclass-n.github.io/cognipick/`
- **정직 표기**
  - 수요 수치는 공공 데이터 분포를 흉내 낸 **시드 데이터**다. 실제 채용공고 수집 파이프라인은 로드맵이다
  - 모니터링 KPI는 **30일치 시드 지표**(`seed_metrics`)다
  - Gemini·OAuth는 키를 등록해야 실제로 연동된다. 추천·진단 품질을 수치로 잰 지표는 없다
  - TiDB 실연결, Alembic, 영상 녹화는 예정이다
- **사용 금지 표현:** 응답 속도·정확도 수치, 사용자 수·만족도, 추천 CTR·전환율을 실측처럼 쓰는 것, 매출·도입 실적, "AI가 정확히 예측"

## 4. 디자인 — "Open Syllabus · 강의 교재 × 학사 운영 콘솔"

기존 Pages(다크 인디고 카드 그리드)와도, 발표자료의 'Skill Metro' 노선도와도 **완전히 다른 레이아웃**으로 만듭니다.
페이지 자체가 **한 권의 강의 교재**입니다. 방문자는 표지를 넘기고, 차시를 수강하며(스크롤), 오답노트와 성적표를 거쳐 **수료증**을 받습니다.
학습자가 보는 면은 **종이 노트(라이트)**, 운영자가 보는 면은 **운영 콘솔(잉크 다크)**입니다. 두 면이 번갈아 나와 **"학습 플랫폼 + 운영 시스템"이라는 두 얼굴**을 레이아웃의 리듬으로 표현합니다.

### 4.1 컬러 토큰 (서비스 `frontend/src/index.css`에서 가져옴 + 종이 토큰 신규)

| 역할 | 토큰 | 값 |
|---|---|---|
| 종이(학습자 면) | `--paper` / `--paper-2` | `#f7f6f1` / `#efeee6` (신규) |
| 괘선 · 여백선 | `--rule` / `--margin` | `#dfe3ee` / `#c7c1ff`(brand-200) |
| 잉크(본문 · 콘솔 배경) | `--ink` / `--ink-2` | `#0b0e2c` / `#151a45` |
| 보조 글자 | `--muted` | `#626786` |
| 브랜드(강조 1종) | `--brand` / `--brand-deep` | `#4a3aff` / `#2e22a8` |
| 형광펜(하이라이트 전용) | `--highlight` | `#d9fbef`(accent-soft) |
| 완료 · 이수(상태 전용) | `--accent` / `--accent-ink` | `#20d6a5` / `#067a5c` |
| 첨삭 빨간펜(오답노트 전용) | `--danger` | `#e5484d` |

- 강조는 **브랜드 인디고 1종**만 씁니다. 민트는 "완료·이수" 상태, 빨강은 오답노트 첨삭에만 씁니다(장식 금지).
- 대비는 4.5:1 이상이어야 하고, 종이 위 민트 글자는 `--accent-ink`로 씁니다.

### 4.2 타이포그래피

- 제목: **Sora**(Google Fonts CDN) → 실패 시 Pretendard. 본문: **Pretendard Variable**(CDN) → `"Noto Sans KR", system-ui, "Malgun Gothic"`
- 강의 코드·수식·API 경로: `JetBrains Mono` → `ui-monospace, Consolas`
- 차시 번호(`01`, `02`…)는 120–180px 초대형 얇은 숫자로, 교재 장 표지처럼 섹션 왼쪽 여백에 겹쳐 배치합니다
- 숫자는 `tabular-nums`로 맞춥니다

### 4.3 시그니처 모티프 (모두 인라인 SVG·CSS로만, 이미지 파일 금지)

1. **교재 표지** — 히어로는 책 표지입니다. 왼쪽에 책등 띠(세로 제목 `COGNIPICK · VOL.1 · 3조`), 오른쪽 위에 판차 라벨(`2026 · Final Project`)을 둡니다. 첫 로딩 때 표지가 0.6초 동안 한 번 살짝 넘어가며 열린 뒤 멈춥니다.
2. **목차 = 커리큘럼 사이드바 + 진도율** — 데스크톱 왼쪽에 고정 목차를 둡니다. 각 차시 옆 체크박스가 그 섹션을 지나면 ✓(민트)로 바뀌고, 맨 위 진도 바와 `진도율 NN%`가 스크롤 진행률에 맞춰 올라갑니다. 서비스의 강의 진도 바와 같은 메타포입니다. 모바일에서는 하단의 얇은 진도 바 + 목차 드로어로 바꿉니다.
3. **괘선 노트 + 여백 주석** — 학습자 면 배경은 옅은 괘선(`--rule`)에 왼쪽 여백선(`--margin`)을 긋습니다. 핵심 문장 옆 여백에는 **"면접 포인트"** 메모 박스를 손메모 느낌으로 기울여 붙입니다(최대 1–2°).
4. **형광펜** — 핵심 구절은 화면에 들어올 때 `--highlight`가 왼쪽에서 오른쪽으로 한 번 칠해집니다(`background-size` 전환).
5. **강의 코드 배지** — 카드·단계 번호는 `CP-101`, `CP-102`… 형식의 수강편람 학수번호로 표기합니다. 운영 콘솔 면은 `OPS-01`… 형식을 씁니다.
6. **운영 콘솔 면** — 잉크 다크 배경에 모노 서체 상태줄(`admin@cognipick · role: admin_readonly · GET only`)을 둡니다. 표는 학사 관리 시스템 같은 행 단위 그리드로 만듭니다.
7. **오답노트** — 트러블슈팅은 빨간펜 첨삭으로 보여 줍니다. 틀린 줄에 취소선, 옆에 고친 답과 ✓를 적습니다.
8. **성적표 · 수료증** — 정직 보드는 성적표(transcript) 양식으로, 자료 모음은 테두리 문양과 직인(로고 Pebble 모양 SVG 도장)이 있는 수료증으로 만듭니다.

### 4.4 레이아웃·모션·반응형·접근성

- **레이아웃:** 최대 폭 1200px. 본문 칼럼 + 여백 주석 칼럼(교재 2단 구성). 섹션 간격 120px(모바일 72px). 카드 모서리 4–8px로 종이 카드 느낌을 냅니다(둥근 알약형 남용 금지).
- **모션**
  - 화면 진입 시 `fade-up` 0.5s(IntersectionObserver)
  - 헤더는 스크롤 시 종이색 반투명 + 블러. 단, 드로어는 헤더 **바깥**에 둡니다(`backdrop-filter` 부모 안의 `fixed` 요소는 위치가 깨지는 문제가 서비스에서 실제로 있었음)
  - 표지 넘김 · 형광펜은 1회만
  - `prefers-reduced-motion: reduce`면 모든 애니메이션과 자동 재생을 끕니다
- **반응형:** ≥1280 목차 사이드바 + 여백 주석 칼럼 · ≥768 사이드바 숨김(주석은 본문 안으로) · 모바일 1열. 모바일 메뉴는 햄버거↔X 아이콘이 바뀌는 오른쪽 드로어(서비스와 같은 패턴)로 만듭니다.
- **접근성:** 모든 버튼에 `aria-label`, 포커스 링은 브랜드 2px + 오프셋 2px. 상태는 **색 + 텍스트/아이콘**으로 함께 표시하고, 퀴즈는 `fieldset`/`legend` + 라디오로 만들어 키보드로 풀 수 있게 합니다.

## 5. 페이지 구성 — "교재를 넘기며 수강하는" 차시별 레이아웃

| 차시 | 면 | 섹션 | 구성 | cognipick다운 포인트 |
|---|---|---|---|---|
| — | — | 헤더 | 로고(Pebble 마크 + `cognipick`) + 메뉴(진단 · 수요 · Pick · 튜터 · 운영 · 기술 · 팀 · 자료) + `서비스 열기` 버튼 | 메뉴 옆에 학수번호를 작게 병기 (`CP-102 진단`) |
| 표지 | 종이 | 히어로 | 책 표지 + 슬로건 · 한 줄 정의 · 저자(팀 4인) · 버튼 3개(`라이브 서비스` · `발표자료 PPTX` · `GitHub`). 오른쪽에 **"1분 미니 진단" 퀴즈 카드** | 5.1 — 포트폴리오 안에서 실제 추천 알고리즘을 체험 |
| 머리말 | 종이 | 왜 만들었나 | 문제 3개(역량을 모르고 강의를 고름 · 자기 수준을 모름 · 추천 후 학습이 끊김)를 교재 "학습 목표" 박스로 | 여백 주석 "면접 포인트: 감 대신 데이터" |
| Lesson 01 | 종이 | 기업 수요 분석 | `demand.png` + 기능(직무·산업·지역 필터, TOP 역량·점유율, 최근 3개월 급상승, 워드클라우드, 자동 인사이트) + `GET /api/demand/overview` | 직무별 기초 가중치(`JOBS`)를 직접 그린 SVG 막대로. 라벨 `시드 데이터 기준` |
| Lesson 02 | 종이 | AI 역량 진단 → 갭 | `diagnosis.png` + 점수식 · 요구 수준식 · 갭식을 **교재 공식 박스**(수식 조판 느낌, 모노 서체)로 | Gemini 문항 생성 ↔ 문제은행 폴백(`engine` 필드)을 각주로 |
| Lesson 03 | 종이 | 맞춤 학습 Pick | `pick.png` + 추천 점수식 + **3단계 로드맵 타임라인**(기초 → 핵심 → 실전·심화, 주수 표기) | 타임라인은 교재 진도표 모양 |
| Lesson 04 | 종이 | AI 튜터 | `tutor.png` + 흐름(질문 토큰·역량 태그 → 강의 코퍼스 검색 → 근거 강의 `sources` → SSE 스트리밍) | 수업 Q&A 노트 양식. 답변 한 줄이 타자 치듯 나오는 데모(정적 예시 문장, `페이지 내 예시` 라벨) |
| OPS-01 | 콘솔 | 관리자 · 모니터링 | `admin.png` + 운영 기능(회원 권한·삭제, 강의·역량·공지 CRUD, KPI·일별 시리즈) | KPI 영역에 `30일 시드 지표` 테이프 라벨 필수. 실제 숫자는 적지 않음 |
| OPS-02 | 콘솔 | 권한 · 이중 방어 | 역할 카드 4장 = **학생증·교직원증**(learner 학생증 · company 기업 연수증 · admin 교직원증 `KEY ONLY` · admin_readonly 참관증 `READ ONLY`) → 흐름(화면 버튼 비활성 → **미들웨어 403** → 토스트 안내) + `admin_ro.png` · `admin_users.png` | 콘솔 상태줄에 실제 차단 응답 형태(`403 Forbidden`) 표시 |
| OPS-03 | 콘솔 | 배포 파이프라인 | **학사 일정표** 모양 4단계: `main push → paths-filter(backend/** · frontend/**) → pytest / npm build → render-deploy.sh(서비스 조회 → rootDir 교정 → 배포 → live 대기)` | "Deploy Hook 미사용 · 시크릿 1개" 강조 |
| Lesson 05 | 종이 | 아키텍처 · 기술 선택 | 인라인 SVG 다이어그램(브라우저 → Render Static/Netlify → FastAPI(Docker) → `read_only_guard` → 라우터 5 → SQLite/TiDB, 옆으로 Gemini · OAuth 3사) + "왜 이 스택인가" 표 5행(FastAPI · SQLAlchemy+SQLite/TiDB · Gemini REST+폴백 · 직접 그린 SVG 차트 · Render REST API 배포) + 9테이블 ERD(SVG) | 다이어그램은 교재 도해(Fig. 5-1) 캡션 형식 |
| 화보 | 종이 | 화면 갤러리 | 실제 스크린샷 9–11장을 **교재 화보 페이지**(Fig. 번호 캡션)로. 클릭하면 **같은 자리에서 확대**(라이트박스 금지, 주변 칸이 밀려남) | 모든 캡션에 `실제 서비스 화면 · 시드 데이터` |
| 오답노트 | 종이 | 트러블슈팅 6건 | 빨간펜 첨삭 형식: 문제(취소선) → 원인 → 해결(✓) | 6건: Render rootDir로 Dockerfile 미발견 → 스크립트 자동 교정 · `DATABASE_URL` 플레이스홀더 기동 실패 → SQLite 폴백 · Deploy Hook 관리 부담 → REST API + 단일 시크릿 · Tailwind v4 `@apply` 불가 → `@utility` · `backdrop-filter`로 드로어 위치 오류 → 블러 제거 · SPA 딥링크 404 → Rewrite/`try_files` |
| 성적표 | 콘솔 | 정직 보드 | 3열: **이수(민트)** — 인증·OAuth 구조·4역할·수요 대시보드·진단·Pick·튜터·관리자·자동 배포·pytest 9 / **시드(노랑 대신 브랜드 연보라)** — 수요 통계·모니터링 KPI / **수강 예정(회색)** — 실수집 크롤러·TiDB 실연결·Alembic·정량 평가셋·영상 녹화 | 면접관의 꼬리 질문을 미리 막는 장치 |
| 교수진 | 종이 | 팀 | 4인 카드 = **교수 소개 카드**(이니셜 원형 아바타 · 역할 · "담당 과목" = 맡은 모듈 · 학수번호). 김모란 카드에 `조장`·`발표` 배지 | 인물 사진 없음 |
| 강의실 | 콘솔 | 영상 · 발표 | 6절 — 강의 영상 슬롯 + **차시표**(`presentation.md` 16장 · 누적 시각) | 영상이 없으면 "녹화 예정" 슬레이트 |
| 수료증 | 종이 | 자료 | 수료증 본문에 자료 목록: 서비스 · API 문서 · Netlify 데모 · 발표자료 PPTX(16장) · 발표 대본 · 산출물 hwpx 5종 · 진행일지 5종 · PDF 10개 · GitHub · Actions. 하단에 직인 + "위 사람은 cognipick 과정을 성실히 수강하였기에 이 증서를 수여합니다" 같은 장난 문구 1줄 허용 | 외부 링크는 `target="_blank" rel="noopener"` |
| 판권 | 종이 | 푸터 | 교재 판권면 형식: 발행 2026 · 지은이 3조 · 과정명 · 데이터 출처(AI Hub · 공공데이터포털 · 고용24 — 현재는 분포를 흉내 낸 시드) · © 2026 cognipick | — |

### 5.1 표지 "1분 미니 진단" (차별화 포인트)

- 직무 선택 칩 6개(`catalog_data.py`의 `JOBS` 키). 기본값은 데이터 분석가입니다.
- 선택한 직무의 역량 중 **3문항**을 `catalog_data.py`의 `QUESTIONS`에서 **원문 그대로** 옮겨 퀴즈로 냅니다. 선택지 4개 + 자신감 1–5 슬라이더를 둡니다.
- `채점하기`를 누르면 서비스와 **같은 공식**으로 계산합니다(3절 알고리즘).
  - 점수 = 정답 60 + 자신감 × 8. 답하지 않은 역량은 20
  - 요구 수준은 `JOBS[직무]` 기초 가중치로 `55 + 40 × w / max(w)`를 **근사**합니다
  - 결과는 갭 막대(요구 vs 내 점수, 직접 그린 SVG) + 준비도 % + **추천 강의 3개**(3절 추천 점수식으로 `COURSES` 18개 중 상위, 매칭률 · "○○ 갭을 N pt 줄여줍니다" 사유)
- 카드 아래에 작은 회색 글씨로 반드시 표기합니다: **"페이지 내 근사 계산 · 실제 서비스는 최근 3개월 수요 데이터로 요구 수준을 산출합니다"**
- `실제 서비스에서 진단받기` 버튼 → `https://cognipick.onrender.com/diagnosis`(로그인 필요 안내)
- 데이터·함수는 `catalog_data.py` · `learn.py`에서 옮기고, 주석에 출처 파일 경로와 커밋 `3d1352a`를 적습니다. 서버 호출은 하지 않습니다(완전 정적).

## 6. 강의실 (영상 · 발표) 요구사항

### 6.1 데이터 구조 — 파일이 생기면 `src`만 채우면 되게

```js
const VIDEOS = [
  {
    id: 'talk', code: 'LEC-01', title: '발표 · 시연 본편', status: 'planned', // 파일이 생기면 'ready'
    src: '', poster: 'docs/assets/web/home.webp', track: '', duration: '19:20 (목표)',
    // presentation.md 장별 누적 시각에서 각 장의 시작 시각(초)을 계산해 넣는다 (예: 2장 = 0:40 → 40)
    chapters: [ /* { t, code: 'S-01', label: '표지', note: '' } … 16장 */ ],
  },
];
```

- `chapters`는 `docs/presentation.md`의 `## N. 제목 _(M:SS 누적 · K초)_` 16개 헤더에서 뽑아 하드코딩합니다. 장 N의 시작 = 장 N−1의 누적 시각입니다. 작성 후 표와 대조해 확인합니다. 라벨에는 **"발표 대본 기준 예정 시각"**이라고 표기합니다.
- `status: 'planned'`이면 강의실 모니터에 **"녹화 예정" 슬레이트**를 띄웁니다.
  - 슬레이트 구성: 칠판 질감의 CSS 배경 + `LEC-01 · 녹화 준비 중` + `발표 대본 읽기` · `발표자료 PPTX` 버튼
  - 차시표 칩을 클릭하면 `presentation.md`의 해당 장 앵커로 엽니다(GitHub blob URL + `#` 앵커)
- `status: 'ready'`이면 6.2 동작을 그대로 켭니다. **영상 파일을 만들거나 가짜 영상·가짜 포스터를 넣지 않습니다.**

### 6.2 (ready일 때) 썸네일 → 같은 자리 재생

1. 처음에는 `poster` + 중앙 재생 버튼 + 길이 칩 + `LEC-01` 라벨만 보입니다. `<video preload="none">`
2. 클릭하면 같은 16:9 영역(`aspect-ratio`)에서 0.3초 크로스페이드로 `<video controls playsinline>`로 바꾸고 바로 `play()`합니다. 레이아웃이 밀리면 안 됩니다(CLS 0).
3. 차시표 칩(출석부 모양: 차시 코드 + 시각 + 제목)을 클릭하면 `currentTime = t`로 이동합니다. `timeupdate`로 현재 차시는 브랜드색 "수강 중", 지난 차시는 ✓ "출석"으로 표시합니다.
4. 각 차시 섹션 끝에 `▶ 발표에서 보기 07:15` 버튼을 두고 `playAt('talk', t)`를 호출합니다(planned면 대본 앵커로 이동).
5. 키보드: Space · M · F · C · ←/→ 5초. 재생 실패 시 슬레이트로 돌아가고 GitHub 링크를 보여 줍니다.

## 7. Pages 배포 · 이미지 준비

- 배포는 **브랜치 루트 방식을 유지**합니다(`main` / `/ (root)`). 경로는 모두 **상대 경로**로 씁니다(`docs/assets/web/...`). 하위 경로 `/cognipick/`에서 동작하는지 확인합니다.
- 워크플로를 추가·수정하지 않습니다. Pages 미활성 상태면 최종 보고에 활성화 방법을 적습니다(사용자가 직접 설정).
- 이미지: `docs/assets/*.png` → 1600px 폭(모바일 컷은 원본 폭) **WebP q≈80** 사본을 `docs/assets/web/`에 만듭니다. `.venv`의 Pillow 또는 ffmpeg를 쓰고, 둘 다 없으면 보고합니다. 원본 PNG는 건드리지 않습니다.
- `<img loading="lazy" width height alt="화면 이름">`. 첫 화면(표지) 이미지는 1장 이하로 둡니다.

## 8. 기술 구현 조건

- 핵심 파일은 **루트 `index.html` 하나**(CSS·JS 내장)입니다. 외부 의존은 폰트 CDN(Sora, Pretendard, JetBrains Mono)과 FontAwesome CDN만 허용하고, 실패해도 레이아웃은 유지돼야 합니다. Mermaid 등 다이어그램 라이브러리는 금지이며, 다이어그램은 인라인 SVG/CSS로 그립니다.
- 프레임워크·빌드 없이 바닐라 JS(ES2020)로, 즉시 실행 함수 하나에 담습니다.
- 데이터는 상단 배열로 모읍니다: `LESSONS`(목차·진도율) · `JOBS` · `QUESTIONS` · `COURSES`(출처 주석) · `FEATURES` · `ROLES` · `PIPELINE` · `TROUBLES` · `TRANSCRIPT` · `TEAM` · `GALLERY` · `DOCS` · `VIDEOS`. 섹션은 배열을 렌더링해서 만듭니다.
- SEO·공유
  - `<title>cognipick — 기업이 찾는 역량을 데이터로 Pick</title>`, `meta description`
  - OG(`og:image` = `https://fsclass-n.github.io/cognipick/docs/assets/web/home.webp`)
  - 파비콘은 인라인 SVG(서비스 `frontend/public/favicon.svg`와 같은 Pebble 마크)
- `lang="ko"`. `<noscript>`에서도 목차 · 자료 링크 · 발표자료 링크가 보여야 합니다.
- 성능: 첫 로딩 전송량 1.5MB 이하를 목표로 합니다.

## 9. README 점검 (수정 최소화)

- 제목·배지 바로 아래에 다음 줄이 없으면 추가합니다.
  ```markdown
  ### 👉 [포트폴리오 바로가기 — https://fsclass-n.github.io/cognipick/](https://fsclass-n.github.io/cognipick/)
  ```
- 그 밖의 README 내용은 수정하지 않습니다(시연 영상 `[제작 예정]` 표기 유지).

## 10. 검증 (완료 전에 모두 수행)

1. **로컬 서빙:** 저장소 부모 폴더에서 `python -m http.server 8080` → `http://localhost:8080/cognipick/`(하위 경로 재현)
2. **반응형 스크린샷:** Playwright(Edge)로 1920×1080 · 820×1180 · 390×844 전체 페이지를 찍고, 콘솔 오류 0건, 가로 넘침 0건을 확인합니다.
3. **목차·진도율:** 섹션을 지날 때마다 ✓와 진도율 %가 올라가고, 맨 아래에서 100%가 되는지 확인합니다.
4. **미니 진단 교차 검증:** 데이터 분석가 + 임의 답안으로 계산한 점수·갭·준비도·추천 3강을 같은 답안의 **Python 계산**(`learn.py` 공식 + `JOBS` 근사 요구 수준)과 비교해 일치하는지 확인합니다. 직무 6개 모두 결과가 나와야 합니다.
5. **강의실:** planned 슬레이트가 보이고, 차시표 16칩의 시각이 `presentation.md`와 일치하고, 칩 클릭 시 대본 앵커가 열리는지 확인합니다. 영상 요청은 0건이어야 합니다.
6. **갤러리·모션:** 같은 자리 확대/축소, `prefers-reduced-motion`에서 애니메이션 정지, 키보드만으로 퀴즈 풀이·메뉴·드로어 사용이 가능한지 확인합니다.
7. **네트워크:** 스톡 이미지(`frontend/public/images`) 요청 0건, 첫 로딩 전송량을 보고합니다.
8. **링크 전수 검사:** 내부 상대 경로 200, 외부(서비스 · API `/docs` · Netlify · GitHub blob/tree · PPTX · PDF 폴더)가 열리는지 확인합니다.
9. **사실 대조:** 페이지의 모든 숫자(4역할 · 5라우터 · 14페이지 · 9테이블 · pytest 9 · 16장 · 직무 6 · 강의 18 · 역량 18)가 3절과 일치하고, 금지 표현이 0건이며, 시드 라벨이 빠지지 않았는지 확인합니다.
10. **푸시 후 확인:** `https://fsclass-n.github.io/cognipick/`가 200인지(Pages 활성 시) 확인하고, 실제 Pages에서 미니 진단·목차 동작을 다시 확인합니다.

## 11. 최종 결과물

- 루트 `index.html` — Open Syllabus 포트폴리오(교재 표지, 목차·진도율 사이드바, 1분 미니 진단, 학습자 면/운영 콘솔 면 교차, 오답노트, 성적표, 수료증, 강의실 슬롯)
- `docs/assets/web/*.webp` — 스크린샷 경량 사본(원본 보존)
- `README.md` — 포트폴리오 바로가기 한 줄만 보강
- 최종 보고
  - 변경 파일 목록, 검증 스크린샷 3종, 미니 진단 교차 검증 결과표, 첫 로딩 용량
  - `[확인 필요]`: Pages 활성화 여부, 영상 녹화 일정
  - 남은 작업: 영상이 생기면 `VIDEOS.status = 'ready'` + `src`/`track` 입력

---
