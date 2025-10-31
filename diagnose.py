#!/usr/bin/env python
"""진단 스크립트 - Claude Desktop MCP 서버"""

import sys
import subprocess
from pathlib import Path
import json

def check(emoji, title, status, message=""):
    """체크 결과 출력"""
    status_icon = "✅" if status else "❌"
    print(f"{emoji} {title}")
    print(f"   {status_icon} {message}")
    print()
    return status

def main():
    print("=" * 60)
    print("🔍 Image Prompt Generator 진단")
    print("=" * 60)
    print()

    all_ok = True
    project_root = Path(__file__).parent

    # 1. Python 버전
    python_path = project_root / "venv/bin/python"
    if python_path.exists():
        result = subprocess.run([str(python_path), "--version"], capture_output=True, text=True)
        version = result.stdout.strip()
        all_ok &= check("1️⃣", "Python 버전", True, version)
    else:
        all_ok &= check("1️⃣", "Python 버전", False, "venv/bin/python 없음")

    # 2. 패키지 확인
    try:
        import langgraph
        import mcp
        import click
        import rich
        all_ok &= check("2️⃣", "패키지", True, "모든 패키지 설치됨")
    except ImportError as e:
        all_ok &= check("2️⃣", "패키지", False, f"누락: {e.name} - pip install -r requirements.txt 필요")

    # 3. 파일 구조
    files = [
        "app/agents/templates.py",
        "app/workflow/graph.py",
        "mcp_server/server.py",
        "main.py"
    ]
    files_ok = all([(project_root / f).exists() for f in files])
    missing = [f for f in files if not (project_root / f).exists()]
    if files_ok:
        all_ok &= check("3️⃣", "파일 구조", True, "모든 파일 존재")
    else:
        all_ok &= check("3️⃣", "파일 구조", False, f"누락: {', '.join(missing)}")

    # 4. MCP 서버 테스트
    try:
        sys.path.insert(0, str(project_root))
        from app.workflow.graph import create_workflow
        workflow = create_workflow()
        result = workflow.invoke({"topic": "테스트"})
        server_ok = "final_output" in result
        all_ok &= check("4️⃣", "MCP 서버 로직", server_ok, "워크플로우 정상" if server_ok else "워크플로우 오류")
    except Exception as e:
        all_ok &= check("4️⃣", "MCP 서버 로직", False, f"오류: {e}")

    # 5. Claude Desktop 설정
    config_path = Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"
    if config_path.exists():
        try:
            with open(config_path) as f:
                config = json.load(f)
            if "mcpServers" in config and "image-prompt-generator" in config["mcpServers"]:
                all_ok &= check("5️⃣", "Claude Desktop 설정", True, "image-prompt-generator 설정됨")
                server_config = config["mcpServers"]["image-prompt-generator"]
                print(f"   명령: {server_config['command']}")
                print(f"   인자: {server_config['args'][0]}")
                print()
            else:
                all_ok &= check("5️⃣", "Claude Desktop 설정", False, "image-prompt-generator 설정 없음 - setup_claude_desktop.py 실행 필요")
        except Exception as e:
            all_ok &= check("5️⃣", "Claude Desktop 설정", False, f"설정 읽기 오류: {e}")
    else:
        all_ok &= check("5️⃣", "Claude Desktop 설정", False, "설정 파일 없음 - setup_claude_desktop.py 실행 필요")

    # 6. CLI 테스트
    try:
        from app.workflow.graph import create_workflow
        workflow = create_workflow()
        result = workflow.invoke({"topic": "CLI 테스트"})
        cli_ok = "사진작가" in result["final_output"]
        all_ok &= check("6️⃣", "CLI 기능", cli_ok, "정상 작동" if cli_ok else "오류 발생")
    except Exception as e:
        all_ok &= check("6️⃣", "CLI 기능", False, f"오류: {e}")

    # 요약
    print("=" * 60)
    if all_ok:
        print("✅ 모든 테스트 통과!")
    else:
        print("⚠️  일부 문제 발견")
    print("=" * 60)
    print()
    print("📋 다음 단계:")
    print("1. Claude Desktop을 완전히 종료")
    print("2. Claude Desktop 재시작")
    print("3. 새 대화에서 '이미지 프롬프트 생성해줘' 입력")
    print()
    print("자세한 내용: TEST_GUIDE.md 참고")
    print("=" * 60)

if __name__ == "__main__":
    main()
