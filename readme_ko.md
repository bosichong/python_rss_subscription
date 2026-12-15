# Python RSS 구독 리더

> 버전: 1.0.0

feedparser 모듈로 작성된 RSS 구독 리더(GUI).

**한국어**(이 문서) | [Deutsch](readme_de.md) | [English](readme.md) | [Español](readme_es.md) | [Français](readme_fr.md) | [Italiano](readme_it.md) | [日本語](readme_ja.md) | [Português](readme_pt.md) | [Tiếng Việt](readme_vi.md) | [简体中文](readme_zh.md) | [繁體中文](readme_zh_TW.md)

## 기능

- 여러 RSS 소스 구독
- 기사를 동시에 가져와 효율 향상
- 상대 시간 표시(예: "3일 전", "2시간 전")
- 다양한 시간 형식 지원(RFC 2822, ISO 8601 등)
- 그래픽 인터페이스(GUI), 소스 추가/삭제, 필요 시 새로고침
- 가져오기 결과를 로컬 캐시, 캐시 지속 시간 설정 가능(1/2/3/5/10/24시간)
- **자동 가져오기 없음**: 캐시가 만료되면 "캐시 유효 시간이 지났습니다. 새로고침 버튼으로 RSS를 갱신하세요"라고 안내만 하고, 사용자가 새로고침 버튼을 눌러야 다시 가져옵니다
- 읽음 상태를 로컬에 저장해 재시작 후에도 유지
- 상단 도구 모음에 설정 집중: 기사 시간 범위(최근 N일), 동시 수, 요청 시간 초과, 캐시 지속 시간
- 시간 범위/캐시 지속 시간 변경은 로컬 재필터링·재렌더만 수행, 네트워크 요청 없음
- 가져오기는 항상 최근 7일치 기사 보존(가져오기 창과 표시일수 분리), 표시일수 전환 즉시 반영
- 목록에서 기사를 선택하면 읽음으로 표시(기록은 디바운스 처리)
- 날짜를 해석하지 못하는 기사를 소리 없이 숨기지 않음
- 도구 모음 "읽지 않음만" 스위치; 왼쪽 창의 각 소스에 읽지 않음 수 표시(예: `example.com (3)`)
- 가져오기 실패 소스는 왼쪽 창에 적색 표시, 실패 수는 상태 표시줄에서 합산
- 실패 기록을 영구 저장(오류 메시지/시각/연속 횟수), 재시작 후에도 확인 가능; 메뉴 "수집 실패 기록"에서 상세 확인; 소스가 복구되면 기록 자동 삭제
- 왼쪽 창 "이 소스 새로고침": 선택한 소스만 새로고침, 다른 소스는 건드리지 않음
- 메뉴 "읽음 표시 지우기": 읽음 집합을 비워 모든 기사를 읽지 않음으로 다시 표시
- 인터페이스 언어 11종 지원: 간체·번체 중국어, 영어, 일본어, 한국어, 스페인어, 포르투갈어, 프랑스어, 독일어, 이탈리아어, 베트남어(도구 모음 드롭다운, 첫 실행 시 시스템 locale로 자동 감지, 선택은 config.json에 저장)

## 국제화(i18n)

UI는 기본 11개 언어를 지원하며, 도구 모음 드롭다운에서 전환 가능합니다. 언어는 첫 실행 시 시스템 locale에서 자동 감지되어 `config.json`(`language` 필드)에 저장됩니다.

| 언어 | 문서 |
|---|---|
| Deutsch (`de_DE`) | [Deutsch](readme_de.md) |
| English (`en_US`) | [English](readme.md) |
| Español (`es_ES`) | [Español](readme_es.md) |
| Français (`fr_FR`) | [Français](readme_fr.md) |
| Italiano (`it_IT`) | [Italiano](readme_it.md) |
| 日本語 (`ja_JP`) | [日本語](readme_ja.md) |
| **한국어 (`ko_KR`)** | **한국어**(이 문서) |
| Português (`pt_BR`) | [Português](readme_pt.md) |
| Tiếng Việt (`vi_VN`) | [Tiếng Việt](readme_vi.md) |
| 简体中文 (`zh_CN`) | [简体中文](readme_zh.md) |
| 繁體中文 (`zh_TW`) | [繁體中文](readme_zh_TW.md) |

번역 키가 부족해도 간체 중국어 → 영어 순서로 폴백하므로 부분 번역에도 앱이 충돌하지 않습니다. 새 번역 기여를 환영합니다(아래 기여 항목 참고).

## 스크린샷

![gui](gui.webp)

## 로컬 실행

> 아래 단계는 AI 에이전트에 그대로 전달할 수 있습니다: 환경 체크 → 의존 설치 → 검증.

**필수 조건**

- Python 3.8+(`python3 --version` 확인)
- pip 사용 가능(`pip --version` 확인)

**설치 단계**

```bash
# 1. 저장소 클론
git clone https://github.com/bosichong/python_rss_subscription
cd python_rss_subscription

# 2. 의조 설치
pip install -r requirements.txt
```

**에이전트 검증 체크리스트**(각 단계 통과 후 다음으로):

- [ ] `python3 --version` 정상 출력
- [ ] `pip install -r requirements.txt` 오류 없음(feedparser, requests 설치)
- [ ] `python3 -c "import feedparser, requests"` 오류 없음
- [ ] `python3 gui.py` 실행 시 창이 정상으로 열림(첫 실행 시 config.json 자동 생성, 기본 구독 소스에 저자 블로그 포함)

**흔한 문제**:

- pip 느림: `-i https://pypi.tuna.tsinghua.edu.cn/simple` 추가(중국 미러)
- tkinter 없음(Linux): `sudo apt install python3-tk`
- 첫 실행 후 인간에게 안내: "새로고침" 버튼으로 기사를 가져오고, 왼쪽 창 "＋ 추가"로 자신의 소스를 구독

### 프로그램 실행

```bash
  python gui.py
```

또는 실행 스크립트를 더블 클릭(프로젝트 디렉터리로 자동 전환, 이름·확장자는 OS에 맞춤):

- Windows: `rss-Windows.bat` 더블 클릭
- macOS: `rss-Mac.command` 더블 클릭
- Linux: `rss-Linux.sh` 더블 클릭(실행 권한 부여)

## 사용 방법

1. 첫 실행 시 config.json 자동 생성(기본 구독 소스에 저자 블로그 https://www.suiyan.cc/feed.xml 포함)
2. 이후 왼쪽 창 "＋ 추가"로 자신의 RSS 소스를 추가/삭제, 설정은 config.json에 자동 저장(로컬 파일, 커밋되지 않음)
3. 첫 실행 후 "새로고침" 버튼을 눌러 기사를 가져오세요

### GUI 조작

- 상단 도구 모음: 새로고침, 최근 N일, 동시 수, 요청 시간 초과(초), 캐시 지속 시간(시간), 검색, 언어 전환
- 메뉴 바: 파일(기사 새로고침/모든 기사 보기/수집 실패 기록/읽음 표시 지우기/종료), 도움말(정보)
- 시작 시 캐시 기사를 자동 로드, 캐시 가져옴 시각과 만료 시각 표시
- 왼쪽 창의 소스를 클릭하면 해당 소스 기사만 표시, "전체 보기"로 복원
- RSS 소스 목록은 각 사이트 최신 기사 시각으로 정렬, 최신순
- 왼쪽 창 "＋ 추가"로 소스 일괄 추가(줄당 하나, 또는 쉼표 구분), "삭제"로 선택 소스 삭제, "이 소스 새로고침"으로 선택 소스만 새로고침
- 기사를 더블 클릭하면 브라우저로 열리고 읽음으로 표시

## 프로젝트 구조

```
.
├── gui.py            # GUI 메인 프로그램
├── rss_core.py       # 핵심 RSS 모듈
├── i18n.py           # 국제화 모듈(11개 언어)
├── config.json       # 설정 파일
├── requirements.txt  # 의조 목록
├── rss-Windows.bat     # Windows 런처
├── rss-Mac.command     # macOS 런처
├── rss-Linux.sh       # Linux 런처
├── gui.webp          # 스크린샷
├── rss.png           # 앱 아이콘
├── zs.jpg            # 후원 이미지(원본; base64로 gui.py에 포함, 실행 시 불필요)
├── readme.md         # 문서(영어, 기본)
├── readme_zh.md      # 문서(간체 중국어)
├── readme_zh_TW.md   # 문서(번체 중국어)
├── readme_ja.md      # 문서(일본어)
├── readme_ko.md      # 문서(한국어, 이 파일)
├── readme_es.md      # 문서(스페인어)
├── readme_pt.md      # 문서(포르투갈어)
├── readme_fr.md      # 문서(프랑스어)
├── readme_de.md      # 문서(독일어)
├── readme_it.md      # 문서(이탈리아어)
└── readme_vi.md      # 문서(베트남어)
```

## 의존

- feedparser >= 6.0.0
- requests >= 2.25.0

## 저자

- 저자: J.sky
- 블로그: https://www.suiyan.cc

## 후원

이 프로젝트가 도움이 되었다면 후원을 고려해 주세요:

![후원](zs.jpg)

## 기여

풀 리퀘스트를 환영합니다: 버그 수정, UX 개선, 새 기능 모두 가능합니다. 새 번역 기여도 환영합니다 — i18n.py에 언어 블록을 추가하면 됩니다(누락된 키는 중국어로 자동 폴백). 아이디어는 먼저 Issue로 설명해 주세요.
