# Image Prompt Generator - Simple

**LLM 없이 템플릿 기반**으로 작동하는 이미지 생성 프롬프트 제너레이터입니다.

## ✨ 특징

- ✅ **LLM 불필요** - API 키나 로컬 LLM 서버 없이 즉시 사용
- ✅ **빠른 실행** - 템플릿 기반으로 즉시 결과 생성 (< 1초)
- ✅ **Claude Desktop 지원** - MCP 서버로 통합 가능
- ✅ **5개 페르소나** - 다양한 관점의 프롬프트
- ✅ **16:9 비율** - 모든 프롬프트 와이드 포맷
- ✅ **LangGraph** - 명확한 워크플로우 구조

## 📸 5가지 페르소나

1. **📸 사진작가** - 조명, 구도, 카메라 앵글
2. **🎨 디지털 아티스트** - 색감, 스타일, 분위기
3. **💻 UI/UX 디자이너** - 레이아웃, 가독성, 사용성
4. **✏️ 일러스트레이터** - 표현 기법, 디테일, 텍스처
5. **🎬 영화 감독** - 스토리텔링, 감성, 장면 연출

## 📊 LangGraph 워크플로우

```mermaid
graph TD
    START([시작: 주제 입력]) --> PHOTO[📸 사진작가<br/>조명, 구도, 카메라]
    PHOTO --> ARTIST[🎨 디지털 아티스트<br/>색감, 스타일, 분위기]
    ARTIST --> UIUX[💻 UI/UX 디자이너<br/>레이아웃, 가독성]
    UIUX --> ILLUST[✏️ 일러스트레이터<br/>표현 기법, 디테일]
    ILLUST --> FILM[🎬 영화 감독<br/>스토리텔링, 감성]
    FILM --> FORMAT[📝 출력 포맷팅<br/>5개 프롬프트 통합]
    FORMAT --> END([종료: 결과 출력])

    style START fill:#e1f5ff
    style PHOTO fill:#fff4e6
    style ARTIST fill:#f3e5f5
    style UIUX fill:#e8f5e9
    style ILLUST fill:#fff3e0
    style FILM fill:#fce4ec
    style FORMAT fill:#e0f2f1
    style END fill:#e1f5ff
```

**다이어그램 보기:**
```bash
python main.py visualize
```

## 🚀 빠른 시작

### 1. 설치

```bash
# 저장소 클론
git clone https://github.com/daehyub71/image-prompt-skill-simple.git
cd image-prompt-skill-simple

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # macOS/Linux
# Windows: venv\Scripts\activate

# 의존성 설치 (LangGraph만 필요!)
pip install -r requirements.txt
```

### 2. 실행

```bash
# 프롬프트 생성
python main.py generate --topic "석양이 지는 바다"

# 워크플로우 다이어그램 보기
python main.py visualize

# 다른 예시
python main.py generate --topic "미래 도시의 야경"
python main.py generate --topic "봄날의 벚꽃 정원"
python main.py generate --topic "우주 정거장 내부"
```

## 🖥️ Claude Desktop 통합

**1단계: 자동 설정 (추천)**

```bash
# 가상환경 활성화
source venv/bin/activate

# Claude Desktop 설정 자동화
python setup_claude_desktop.py
```

**2단계: Claude Desktop 재시작**

- Claude Desktop 완전히 종료
- 다시 시작

**3단계: 사용**

Claude Desktop에서:
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

자세한 설정 방법은 [CLAUDE_DESKTOP_SETUP.md](CLAUDE_DESKTOP_SETUP.md)를 참고하세요.

## 📦 출력 예시

```bash
$ python main.py --topic "석양이 지는 바다"
```

```
================================================================================
🎨 이미지 생성 프롬프트 - 5가지 관점
================================================================================

1. 📸 사진작가 (조명, 구도, 카메라 앵글)
--------------------------------------------------------------------------------
Professional photograph of 석양이 지는 바다, golden hour lighting, cinematic
composition, shot with DSLR camera, rule of thirds, shallow depth of field,
dramatic natural lighting, high detail, photorealistic, aspect ratio 16:9

2. 🎨 디지털 아티스트 (색감, 스타일, 분위기)
--------------------------------------------------------------------------------
Digital art of 석양이 지는 바다, vibrant color palette, artistic style,
dreamy atmosphere, soft brush strokes, impressionistic, beautiful color
gradients, ethereal mood, creative composition, aspect ratio 16:9

... (5개 프롬프트)
```

## 🏗️ 프로젝트 구조

```
image-prompt-skill-simple/
├── app/
│   ├── agents/
│   │   └── templates.py            # 5개 페르소나 템플릿
│   ├── workflow/
│   │   └── graph.py                # LangGraph 워크플로우
│   └── state.py                    # 상태 정의
├── mcp_server/
│   └── server.py                   # Claude Desktop MCP 서버
├── main.py                         # CLI 진입점
├── setup_claude_desktop.py         # Claude Desktop 자동 설정
├── CLAUDE_DESKTOP_SETUP.md         # 설정 가이드
├── requirements.txt                # 의존성
└── README.md
```

## 🎯 장점

### LLM 기반 vs 템플릿 기반

| 항목 | LLM 기반 | 템플릿 기반 (이 프로젝트) |
|------|----------|--------------------------|
| 속도 | 느림 (20-30초) | 빠름 (즉시) |
| 비용 | API 요금 발생 | 무료 |
| 설정 | API 키 / Ollama 필요 | 설치만 하면 OK |
| 다양성 | 매우 높음 | 적당함 (일관성 있음) |
| 안정성 | LLM 의존 | 항상 작동 |

### 언제 사용하나요?

✅ **템플릿 기반 (이 프로젝트)** - 빠르고 간단한 프롬프트가 필요할 때
✅ **LLM 기반** - 매우 창의적이고 다양한 프롬프트가 필요할 때

## 🔧 커스터마이징

[app/agents/templates.py](app/agents/templates.py)에서 각 페르소나의 템플릿을 수정할 수 있습니다:

```python
class PhotographerAgent:
    @staticmethod
    def generate(topic: str) -> str:
        return f"""Your custom template here with {topic}"""
```

## 📚 참고 문서

- [CLAUDE_DESKTOP_SETUP.md](CLAUDE_DESKTOP_SETUP.md) - Claude Desktop MCP 서버 설정 상세 가이드
- [LangGraph 공식 문서](https://langchain-ai.github.io/langgraph/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## 🤝 기여

버그 리포트, 기능 제안, Pull Request 환영합니다!

## 📝 라이선스

MIT License

---

**작성자**: @daehyub71
**버전**: 1.0.0
**최종 업데이트**: 2025-10-28
