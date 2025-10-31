# Claude Desktop 설정 가이드

이 가이드는 Image Prompt Generator를 Claude Desktop에 MCP 서버로 추가하는 방법을 설명합니다.

## 📋 사전 준비

1. **Claude Desktop 설치** - [claude.ai/download](https://claude.ai/download)에서 다운로드
2. **Python 가상환경 설정** - 이미 완료되었다면 건너뛰기

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 🔧 Claude Desktop 설정

### 1. 설정 파일 위치 찾기

**macOS:**
```
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

### 2. 설정 파일 편집

설정 파일을 열고 `mcpServers` 섹션에 다음을 추가하세요:

```json
{
  "mcpServers": {
    "image-prompt-generator": {
      "command": "python",
      "args": [
        "/Users/sunchulkim/src/image-prompt-skill-simple/mcp_server/server.py"
      ],
      "env": {}
    }
  }
}
```

**⚠️ 중요:** 경로는 절대 경로여야 합니다!

**만약 이미 다른 MCP 서버가 있다면:**

```json
{
  "mcpServers": {
    "existing-server": {
      "command": "...",
      "args": ["..."]
    },
    "image-prompt-generator": {
      "command": "python",
      "args": [
        "/Users/sunchulkim/src/image-prompt-skill-simple/mcp_server/server.py"
      ],
      "env": {}
    }
  }
}
```

### 3. 자동 설정 (macOS)

터미널에서 다음 명령어를 실행하면 자동으로 설정됩니다:

```bash
# 백업 생성
cp ~/Library/Application\ Support/Claude/claude_desktop_config.json ~/Library/Application\ Support/Claude/claude_desktop_config.json.backup 2>/dev/null || true

# 설정 추가
python << 'EOF'
import json
import os
from pathlib import Path

config_path = Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"
project_path = "/Users/sunchulkim/src/image-prompt-skill-simple"

# 기존 설정 읽기 (없으면 새로 생성)
if config_path.exists():
    with open(config_path, 'r') as f:
        config = json.load(f)
else:
    config = {"mcpServers": {}}

# mcpServers가 없으면 추가
if "mcpServers" not in config:
    config["mcpServers"] = {}

# image-prompt-generator 추가
config["mcpServers"]["image-prompt-generator"] = {
    "command": "python",
    "args": [f"{project_path}/mcp_server/server.py"],
    "env": {}
}

# 디렉토리 생성
config_path.parent.mkdir(parents=True, exist_ok=True)

# 저장
with open(config_path, 'w') as f:
    json.dump(config, f, indent=2)

print(f"✅ Claude Desktop 설정 완료!")
print(f"📁 설정 파일: {config_path}")
EOF
```

### 4. Claude Desktop 재시작

설정을 적용하려면 Claude Desktop을 완전히 종료하고 다시 시작하세요.

## 🎨 사용 방법

Claude Desktop에서 다음과 같이 사용할 수 있습니다:

### 예시 1: 기본 사용
```
주제 "석양이 지는 바다"로 이미지 프롬프트를 생성해줘
```

### 예시 2: 구체적인 요청
```
"미래 도시의 야경"에 대한 이미지 생성 프롬프트를 5가지 관점에서 만들어줘
```

### 예시 3: 여러 주제
```
다음 주제들에 대한 이미지 프롬프트를 만들어줘:
1. 봄날의 벚꽃 정원
2. 우주 정거장 내부
3. 고양이와 강아지
```

Claude가 자동으로 `generate-image-prompts` 도구를 사용하여 응답합니다!

## 🔍 문제 해결

### 서버가 나타나지 않아요

1. **경로 확인**
   ```bash
   # 절대 경로가 맞는지 확인
   ls -la /Users/sunchulkim/src/image-prompt-skill-simple/mcp_server/server.py
   ```

2. **Python 경로 확인**
   ```bash
   which python
   # 가상환경 경로를 사용하려면:
   # "command": "/Users/sunchulkim/src/image-prompt-skill-simple/venv/bin/python"
   ```

3. **Claude Desktop 로그 확인**
   - macOS: `~/Library/Logs/Claude/mcp*.log`
   - Windows: `%APPDATA%\Claude\logs\`

### 가상환경을 명시적으로 사용하고 싶어요

`claude_desktop_config.json`을 다음과 같이 수정하세요:

```json
{
  "mcpServers": {
    "image-prompt-generator": {
      "command": "/Users/sunchulkim/src/image-prompt-skill-simple/venv/bin/python",
      "args": [
        "/Users/sunchulkim/src/image-prompt-skill-simple/mcp_server/server.py"
      ],
      "env": {}
    }
  }
}
```

### 의존성 오류가 발생해요

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
pip install -r requirements.txt
```

## 📊 서버 상태 확인

수동으로 MCP 서버를 테스트하려면:

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
python mcp_server/server.py
```

정상 작동하면 서버가 대기 상태로 들어갑니다. `Ctrl+C`로 종료하세요.

## 🎯 제거 방법

Claude Desktop 설정에서 제거하려면:

1. `~/Library/Application Support/Claude/claude_desktop_config.json` 열기
2. `"image-prompt-generator"` 섹션 삭제
3. Claude Desktop 재시작

## 💡 팁

- **빠른 실행**: Claude Desktop에서 "이미지 프롬프트 생성해줘"라고만 하면 됩니다
- **다중 주제**: 여러 주제를 한 번에 요청할 수 있습니다
- **템플릿 수정**: [app/agents/templates.py](app/agents/templates.py)에서 프롬프트 템플릿을 커스터마이징하세요
- **오프라인**: 이 도구는 LLM 없이 작동하므로 인터넷 연결이 필요 없습니다

## 📝 참고

- MCP 공식 문서: https://modelcontextprotocol.io/
- Claude Desktop 다운로드: https://claude.ai/download
