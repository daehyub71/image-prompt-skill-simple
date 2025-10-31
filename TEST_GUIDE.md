# 테스트 가이드

## ✅ 설정 완료 확인

MCP 서버가 수정되었습니다. 이제 다음 단계를 따라주세요:

## 🔄 Claude Desktop 재시작

### 1. Claude Desktop 완전히 종료

**macOS:**
```bash
# 방법 1: 메뉴에서
Claude Desktop → Quit Claude

# 방법 2: 터미널에서 강제 종료
pkill -9 "Claude"
```

**Windows:**
- 작업 관리자에서 Claude 프로세스 종료

### 2. Claude Desktop 다시 시작

- 런치패드나 Applications 폴더에서 Claude Desktop 실행
- 완전히 로드될 때까지 기다리기 (5-10초)

## 🧪 테스트

### 1. 새 대화 시작

Claude Desktop에서 새 대화를 시작하세요.

### 2. 다음 중 하나를 입력하세요:

**예시 1:**
```
"석양이 지는 바다"에 대한 이미지 프롬프트를 만들어줘
```

**예시 2:**
```
미래 도시의 야경으로 이미지 생성 프롬프트를 5가지 관점에서 만들어줘
```

**예시 3:**
```
봄날의 벚꽃 정원에 대한 이미지 프롬프트 생성해줘
```

### 3. 예상 결과

Claude가 자동으로 `generate-image-prompts` 도구를 사용하여 다음과 같은 형식의 결과를 반환합니다:

```
================================================================================
🎨 이미지 생성 프롬프트 - 5가지 관점
================================================================================

1. 📸 사진작가 (조명, 구도, 카메라 앵글)
--------------------------------------------------------------------------------
Professional photograph of [주제], golden hour lighting, cinematic composition...

2. 🎨 디지털 아티스트 (색감, 스타일, 분위기)
--------------------------------------------------------------------------------
Digital art of [주제], vibrant color palette...

... (총 5개 페르소나)
```

## 🔍 문제 해결

### ❌ "Server disconnected" 오류가 계속 나타나면

**1단계: 수동으로 서버 테스트**

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
python mcp_server/server.py
```

- 오류 없이 "Image Prompt Generator MCP server starting..." 메시지가 나오면 정상
- `Ctrl+C`로 종료

**2단계: Python 경로 확인**

```bash
/Users/sunchulkim/src/image-prompt-skill-simple/venv/bin/python --version
```

Python 3.9 이상이어야 합니다.

**3단계: 의존성 재설치**

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

**4단계: Claude Desktop 로그 확인**

```bash
# macOS
tail -f ~/Library/Logs/Claude/mcp*.log

# 최신 로그 보기
ls -lt ~/Library/Logs/Claude/mcp*.log | head -1 | awk '{print $NF}' | xargs tail -50
```

### ❌ 도구가 리스트에 나타나지 않으면

1. **설정 파일 확인**
   ```bash
   cat ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

2. **경로가 정확한지 확인**
   ```bash
   ls -la /Users/sunchulkim/src/image-prompt-skill-simple/mcp_server/server.py
   ls -la /Users/sunchulkim/src/image-prompt-skill-simple/venv/bin/python
   ```

3. **설정 다시 실행**
   ```bash
   cd /Users/sunchulkim/src/image-prompt-skill-simple
   source venv/bin/activate
   python setup_claude_desktop.py
   ```

### ✅ 성공 확인 방법

Claude Desktop 설정에서:
- **"로컬 MCP 서버"** 섹션에 `image-prompt-generator`가 보임
- 상태가 **"연결됨"** 또는 녹색으로 표시됨

## 💡 추가 팁

### CLI에서 직접 테스트

Claude Desktop과 별개로 CLI에서도 사용 가능합니다:

```bash
cd /Users/sunchulkim/src/image-prompt-skill-simple
source venv/bin/activate
python main.py --topic "테스트 주제"
```

### 템플릿 커스터마이징

[app/agents/templates.py](app/agents/templates.py)를 수정하여 프롬프트를 커스터마이징할 수 있습니다.

### 로그 레벨 조정

`mcp_server/server.py`의 로깅 레벨을 변경하려면:

```python
logging.basicConfig(level=logging.DEBUG)  # 더 자세한 로그
```

## 📞 여전히 안 되면?

1. Claude Desktop을 완전히 제거하고 재설치
2. 프로젝트 디렉토리에서 `python setup_claude_desktop.py` 재실행
3. README.md와 CLAUDE_DESKTOP_SETUP.md 참고
