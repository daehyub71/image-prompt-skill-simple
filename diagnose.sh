#!/bin/bash
# Claude Desktop MCP 서버 진단 스크립트

echo "=================================="
echo "🔍 Image Prompt Generator 진단"
echo "=================================="
echo ""

# 1. Python 버전 확인
echo "1️⃣ Python 버전 확인"
if [ -f "venv/bin/python" ]; then
    ./venv/bin/python --version
    echo "   ✅ Python 찾음"
else
    echo "   ❌ Python venv 없음"
fi
echo ""

# 2. 의존성 확인
echo "2️⃣ 패키지 확인"
source venv/bin/activate 2>/dev/null
if python -c "import langgraph, mcp, click, rich" 2>/dev/null; then
    echo "   ✅ 모든 패키지 설치됨"
else
    echo "   ❌ 패키지 누락 - pip install -r requirements.txt 실행 필요"
fi
echo ""

# 3. 프로젝트 구조 확인
echo "3️⃣ 파일 구조 확인"
files=(
    "app/agents/templates.py"
    "app/workflow/graph.py"
    "mcp_server/server.py"
    "main.py"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "   ✅ $file"
    else
        echo "   ❌ $file 없음"
    fi
done
echo ""

# 4. MCP 서버 테스트
echo "4️⃣ MCP 서버 시작 테스트"
if python mcp_server/server.py </dev/null 2>&1 | grep -q "Image Prompt Generator MCP server starting"; then
    echo "   ✅ MCP 서버 정상 시작"
else
    echo "   ❌ MCP 서버 시작 실패"
    echo ""
    echo "   오류 출력:"
    python mcp_server/server.py 2>&1 | head -10
fi
echo ""

# 5. Claude Desktop 설정 확인
echo "5️⃣ Claude Desktop 설정 확인"
CONFIG_PATH="$HOME/Library/Application Support/Claude/claude_desktop_config.json"
if [ -f "$CONFIG_PATH" ]; then
    echo "   ✅ 설정 파일 존재: $CONFIG_PATH"
    if grep -q "image-prompt-generator" "$CONFIG_PATH"; then
        echo "   ✅ image-prompt-generator 설정됨"
        echo ""
        echo "   설정 내용:"
        python -m json.tool "$CONFIG_PATH" 2>/dev/null | grep -A 6 "image-prompt-generator"
    else
        echo "   ❌ image-prompt-generator 설정 없음"
        echo "   👉 python setup_claude_desktop.py 실행 필요"
    fi
else
    echo "   ❌ 설정 파일 없음"
    echo "   👉 python setup_claude_desktop.py 실행 필요"
fi
echo ""

# 6. CLI 테스트
echo "6️⃣ CLI 기능 테스트"
if python main.py --topic "테스트" 2>&1 | grep -q "사진작가"; then
    echo "   ✅ CLI 정상 작동"
else
    echo "   ❌ CLI 오류"
fi
echo ""

# 요약
echo "=================================="
echo "📋 진단 완료"
echo "=================================="
echo ""
echo "다음 단계:"
echo "1. Claude Desktop을 완전히 종료"
echo "2. Claude Desktop 재시작"
echo "3. 새 대화에서 '이미지 프롬프트 생성해줘' 입력"
echo ""
echo "자세한 내용: TEST_GUIDE.md 참고"
echo "=================================="
